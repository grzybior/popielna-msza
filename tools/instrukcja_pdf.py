# Generuje instrukcję PDF: python3 tools/instrukcja_pdf.py [wyjście.pdf]
import sys, os, io
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Image as RLImage, KeepTogether, NextPageTemplate)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, 'art')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'out', 'Popielna_Msza_instrukcja.pdf')
VER = open(os.path.join(ROOT, 'VERSION')).read().strip()
FD = '/usr/share/fonts/truetype/dejavu/'
for n, f in (('S', 'DejaVuSerif.ttf'), ('SB', 'DejaVuSerif-Bold.ttf'), ('SI', 'DejaVuSerif-Italic.ttf'), ('SBI', 'DejaVuSerif-BoldItalic.ttf'),
             ('N', 'DejaVuSansCondensed.ttf'), ('NB', 'DejaVuSansCondensed-Bold.ttf')):
    pdfmetrics.registerFont(TTFont(n, FD + f))
pdfmetrics.registerFontFamily('S', normal='S', bold='SB', italic='SI', boldItalic='SBI')

BG = colors.HexColor('#16100e'); PAPER = colors.HexColor('#e6d9c0'); BLOOD = colors.HexColor('#b3261e')
BRASS = colors.HexColor('#c9a24b'); CARD = colors.HexColor('#231915'); DIM = colors.HexColor('#a89a82')
W, H = A4

def sty(name, **kw):
    base = dict(fontName='S', fontSize=10, leading=14.5, textColor=PAPER)
    base.update(kw); return ParagraphStyle(name, **base)
P = sty('p'); SMALL = sty('s', fontSize=8.6, leading=12, textColor=DIM)
H1 = sty('h1', fontName='SB', fontSize=24, leading=28, textColor=BLOOD, spaceAfter=4)
H2 = sty('h2', fontName='SB', fontSize=14, leading=18, textColor=BRASS, spaceBefore=10, spaceAfter=4)
NAME = sty('n', fontName='SB', fontSize=12.5, leading=15, textColor=BRASS)
TAG = sty('t', fontName='N', fontSize=8.3, leading=11, textColor=BLOOD)
BODY = sty('b', fontSize=9.2, leading=13)
CEN = sty('c', alignment=1, fontName='SI', textColor=DIM)

_cache = {}
def crop_cell(fname, cols, rows, c, r, h=None, pad=6):
    """Wycina komórkę arkusza i przycina do niepustych pikseli; zwraca PNG w pamięci."""
    key = (fname, cols, rows, c, r)
    if key in _cache: return _cache[key]
    im = Image.open(os.path.join(ART, fname)).convert('RGBA')
    cw, ch = im.width // cols, im.height // rows
    cell = im.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
    bb = cell.split()[3].point(lambda a: 255 if a > 40 else 0).getbbox()
    if bb: cell = cell.crop((max(0, bb[0] - pad), max(0, bb[1] - pad), min(cell.width, bb[2] + pad), min(cell.height, bb[3] + pad)))
    cell.thumbnail((300, 300))
    b = io.BytesIO(); cell.save(b, "PNG", optimize=True); b.seek(0)
    _cache[key] = (b.getvalue(), cell.width, cell.height); return _cache[key]

def pic(spec, maxw, maxh):
    data, w, h = crop_cell(*spec)
    s = min(maxw / w, maxh / h)
    return RLImage(io.BytesIO(data), w * s, h * s)

def card_row(img, title, tag, text, imgw=34 * mm, imgh=40 * mm):
    cell = [Paragraph(title, NAME)]
    if tag: cell.append(Paragraph(tag, TAG))
    cell.append(Spacer(1, 2)); cell.append(Paragraph(text, BODY))
    t = Table([[pic(img, imgw, imgh), cell]], colWidths=[imgw + 6 * mm, W - 40 * mm - imgw - 6 * mm])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('BACKGROUND', (0, 0), (-1, -1), CARD),
                           ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#4a3328')), ('LEFTPADDING', (0, 0), (-1, -1), 6),
                           ('RIGHTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    return KeepTogether([t, Spacer(1, 4 * mm)])

def table(rows, widths, head=True):
    data = [[Paragraph(str(c), BODY if i or not head else sty('th', fontName='NB', fontSize=9, textColor=BRASS)) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), CARD), ('LINEBELOW', (0, 0), (-1, -1), 0.4, colors.HexColor('#4a3328')),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]))
    return t

def page_bg(c, d):
    c.saveState(); c.setFillColor(BG); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(colors.HexColor('#4a3328')); c.setLineWidth(0.8); c.rect(10 * mm, 10 * mm, W - 20 * mm, H - 20 * mm)
    c.setFont('N', 8); c.setFillColor(DIM)
    c.drawString(16 * mm, 13.5 * mm, f'POPIELNA MSZA · instrukcja · wersja {VER}')
    c.drawRightString(W - 16 * mm, 13.5 * mm, str(d.page)); c.restoreState()

def cover_bg(c, d):
    c.saveState(); c.setFillColor(BG); c.rect(0, 0, W, H, fill=1, stroke=0)
    im = Image.open(os.path.join(ART, 'tytul.jpeg')).convert('RGB')
    r = ImageReader(im); iw, ih = im.size; s = max(W / iw, H / ih)
    c.drawImage(r, (W - iw * s) / 2, (H - ih * s) / 2, iw * s, ih * s)
    c.setFillColor(colors.Color(0.05, 0.03, 0.03, 0.62)); c.rect(0, 0, W, 62 * mm, fill=1, stroke=0)
    c.restoreState()

story = []
# ---- okładka
story += [Spacer(1, 205 * mm),
          Paragraph('INSTRUKCJA GRACZA', sty('ct', fontName='SB', fontSize=24, leading=28, textColor=PAPER, alignment=1)),
          Paragraph('Brutalny horror okultystyczny, rok 1928 · wersja ' + VER, sty('cs', alignment=1, textColor=BRASS, fontSize=11)),
          Paragraph('Stworzył: Grzesiek Ścibior · Testy: Tymek Chrobak, Miłosz Pawlak, Zosia Ścibior, Emilka Pawlak', sty('cc', alignment=1, textColor=PAPER, fontSize=9)),
          NextPageTemplate('body'), PageBreak()]

# ---- wstęp
story += [Paragraph('Popielna Msza', H1),
          Paragraph('Noc, rok 1928. Pociąg staje w miejscu, którego nie ma na żadnej mapie. Na stacji czeka kult, a za nim miasteczko, '
                    'cmentarz, bagna, szpital, katakumby i katedra. Zabijasz bronią palną, żelazem i magią. Wrogowie rozpadają się na kawałki, '
                    'a drzwi, klucze i zagadki stoją między Tobą a następnym poziomem.', P),
          Paragraph('Przejście: Wagony → Stacja → Cmentarz → Zakład Hollowaya → Mokradła → Rynek → Szpital → Katakumby → Katedra → Msza (finał).', SMALL),
          Paragraph('Sterowanie', H2),
          table([['Akcja', 'Klawiatura / mysz', 'Pad (natywny, bez Steam Input)'],
                 ['Ruch / rozglądanie', 'W A S D / mysz', 'lewa gałka / prawa gałka'],
                 ['Strzał / cios', 'lewy przycisk myszy', 'prawy trigger (RT)'],
                 ['Strzał alternatywny', 'prawy przycisk myszy', 'lewy trigger (LT)'],
                 ['Użyj (drzwi, dźwignie, kartki)', 'E lub spacja', 'A'],
                 ['Magia (lewa ręka)', 'F', 'Y'],
                 ['Zdolność postaci', 'R lub G', 'X'],
                 ['Zmiana broni', 'kółko myszy lub klawisze 1–7', 'LB / RB (poprzednia / następna broń)'],
                 ['Menu', 'Esc', 'Start']], [55 * mm, 55 * mm, 60 * mm]),
          Paragraph('Klawisze zmienisz w menu: Opcje → Klawisze → „Popielna Msza”.', SMALL),
          Paragraph('Zasady, które warto znać', H2)]
for t in ['<b>Klucze.</b> Żelazny, kościany i mosiężny otwierają drzwi odpowiedniego koloru. Zamknięte drzwi mają zamek na skrzydle.',
          '<b>Drzwi</b> rozsuwają się na boki. Niektóre zlewają się ze ścianą: to <b>sekrety</b>. Podsumowanie poziomu pokazuje, ile znalazłeś.',
          '<b>Mana</b> nie leży na ziemi. Zdobywasz ją za zabijanie wrogów: +5 za broń palną lub magię, +20 za broń do walki wręcz (także rzucone widły).',
          '<b>Kartki i księgi.</b> Podejdź i naciśnij „Użyj”. Pojawi się ikona dłoni. W środku są wskazówki do zagadek.',
          '<b>Punkty ulepszeń.</b> Po każdym poziomie wybierasz ulepszenie postaci (patrz „Rozwój postaci”). Na ekranie ulepszeń: klawisze 1–5 lub strzałki, zatwierdzasz Enterem / spacją (pad: krzyżak i A).',
          '<b>Limity amunicji</b> są niskie. Każdy rodzaj amunicji ma maksimum, więc nie marnuj nabojów na słabszych wrogów.',
          '<b>Statystyki.</b> Na końcu poziomu zobaczysz zabitych wrogów, sekrety, otrzymane i zadane obrażenia oraz liczbę zgonów. '
          'Log najnowszych poziomów znajdziesz w konsoli (klawisz ~): wpisz <font name="N">pm_statlog</font>. Prześlij go twórcy do poprawy balansu.']:
    story.append(Paragraph('• ' + t, sty('li', leftIndent=10, firstLineIndent=-8, spaceAfter=3)))
story.append(PageBreak())

# ---- bohaterowie
story += [Paragraph('Bohaterowie', H1), Paragraph('Wybierasz jednego z czterech. Każdy ma inną broń startową, zapas many, czar i zdolność specjalną (odnowienie ok. 30 s, krótsze po ulepszeniu „Skupienie”).', P), Spacer(1, 3 * mm)]
heroes = [
    (0, 'Weteran', 'ŻYCIE 100 · MANA MAKS. 50 · SZYBKOŚĆ ŚREDNIA',
     'Żołnierz Wielkiej Wojny w poszarpanym płaszczu. Zaczyna z <b>bagnetem</b>, <b>obrzynem</b> (16 nabojów śrutu) i 12 nabojami do rewolweru. '
     '<b>Czar:</b> wachlarz zielonych igieł (koszt 5 many); z trzecim stopniem Arkan dołącza kula świętego ognia. <b>Zdolność – Okopowy szał:</b> przez 8 s strzela dwa razy szybciej i dostaje o połowę mniej obrażeń. Najbardziej uniwersalny wybór.'),
    (1, 'Wiedźma', 'ŻYCIE 70 · MANA MAKS. 150 · SZYBKOŚĆ WYSOKA',
     'Młoda czarownica z amuletem z kości. Zaczyna z <b>sierpem</b> i największym zapasem many. Szybka, ale krucha. '
     '<b>Czar:</b> szeroki wachlarz igieł (koszt 4 many), najszerszy ze wszystkich postaci. <b>Zdolność – Urok:</b> przez 15 s zwykły wróg, w którego wycelujesz, walczy po Twojej stronie (nie działa na bossów).'),
    (2, 'Ksiądz', 'ŻYCIE 130 · MANA MAKS. 100 · SZYBKOŚĆ NISKA',
     'Heretyk z poparzoną twarzą i żelaznym krzyżem. Wolny, ale twardy. Zaczyna z <b>krzyżem</b>. '
     '<b>Czar:</b> kula świętego ognia (koszt 8 many); każdy stopień Arkan dodaje dwie kule na boki. '
     '<b>Zdolność – Krąg ognia:</b> wybuch płomieni dookoła, 60 obrażeń każdemu wrogowi w pobliżu; za każdego zabitego odzyskuje 10 życia.'),
    (3, 'Szalony Pustelnik', 'ŻYCIE 90 · MANA MAKS. 80 · SZYBKOŚĆ ŚREDNIA',
     'Dziki starzec z krukiem na ramieniu. Zaczyna z <b>widłami</b> (można je rzucić) i <b>samopałem</b> (14 ładunków śrutu). '
     '<b>Czar:</b> wachlarz igieł (koszt 4 many). <b>Zdolność – Obłęd:</b> przez 8 s zadaje podwójne obrażenia.')]
for c, n, tag, tx in heroes:
    story.append(card_row(('postacie.png', 4, 1, c, 0), n, tag, tx, 34 * mm, 44 * mm))
story.append(PageBreak())

# ---- bronie
story += [Paragraph('Bronie', H1), Paragraph('Klawisze 1–7 wybierają broń. Prawy przycisk to strzał alternatywny. Zapas amunicji jest ograniczony, więc dobieraj broń do wroga.', P), Spacer(1, 3 * mm)]
W_ = [
    (('bron_bagnet.png', 4, 1, 0, 0), 'Bagnet', 'WALKA WRĘCZ · slot 1', 'Szybkie pchnięcia (28). Alternatywnie: mocniejsze, wolniejsze pchnięcie (55). Nie zużywa amunicji.'),
    (('przedmioty_rekwizyty.png', 5, 1, 4, 0), 'Widły', 'WALKA WRĘCZ · slot 1', 'Pchnięcie (40). Alternatywnie: rzut widłami na odległość. Zabójstwo rzuconymi widłami daje manę jak cios wręcz.'),
    (('bron_sierp.png', 4, 1, 0, 0), 'Sierp', 'WALKA WRĘCZ · slot 1', 'Szybkie cięcia (30). Alternatywnie: mocny zamach (60).'),
    (('bron_krzyz.png', 4, 1, 0, 0), 'Żelazny krzyż', 'WALKA WRĘCZ · slot 1', 'Wolny, ciężki cios (55). Alternatywnie: potężne uderzenie (100 obrażeń).'),
    (('przedmioty_bronie.png', 5, 1, 4, 0), 'Rewolwer', 'NABOJE REWOLWEROWE · slot 2', 'Celny i oszczędny (22 na strzał). Alternatywnie: seria do czterech szybkich, mniej celnych strzałów.'),
    (('przedmioty_bronie.png', 5, 1, 3, 0), 'Obrzyn', 'ŚRUT · slot 3', 'Strzał z jednej lufy (1 ładunek). Alternatywnie: obie lufy naraz (2 ładunki), szerszy i mocniejszy. Rozrywa wrogów z bliska.'),
    (('bron_samopal.png', 4, 1, 0, 0), 'Samopał', 'ŚRUT · slot 3', 'Jednolufowa broń domowej roboty. Wolna, ale mocny strzał śrutem. Startowa broń Pustelnika.'),
    (('przedmioty_bronie.png', 5, 1, 0, 0), 'Tommy gun', 'NABOJE REWOLWEROWE · slot 4', 'Seria na lewym przycisku, szybkostrzelny, ale pożera amunicję. Alternatywnie: szeroki wachlarz kul naraz. Dobry na watahy.'),
    (('bron_dynamit.png', 4, 1, 0, 0), 'Dynamit', 'LASKI DYNAMITU · slot 5', 'Rzucasz zapaloną laskę. Alternatywnie: rzut wysoki łukiem, na dalszy cel. Obrażenia obszarowe, uważaj na siebie.'),
    (('przedmioty_bronie.png', 5, 1, 1, 0), 'Kołkownica', 'NABOJE REWOLWEROWE (po 2) · slot 6', 'Wyrzutnia drewnianych kołków. Każdy kołek przebija kilku wrogów naraz. Najlepsza na grupy w korytarzu. Wolna.'),
    (('przedmioty_bronie.png', 5, 1, 2, 0), 'Kadzielnica', 'OLEJ · slot 7', 'Strumień ognia na lewym przycisku. Alternatywnie: lepka kula płonącego oleju (12 jednostek), która wybucha płomieniem.')]
for img, n, tag, tx in W_: story.append(card_row(img, n, tag, tx, 40 * mm, 28 * mm))
story.append(PageBreak())

# ---- amunicja i przedmioty
story += [Paragraph('Amunicja i przedmioty', H1), Spacer(1, 2 * mm)]
I = [
    (('przedmioty.png', 5, 1, 0, 0), 'Apteczka', 'LECZENIE', 'Przywraca 25 punktów życia. Apteczek jest mało, więc oszczędzaj.'),
    (('przedmioty.png', 5, 1, 1, 0), 'Naboje rewolwerowe', 'AMUNICJA', 'Do rewolweru, Tommy guna i Kołkownicy. Limit: 36.'),
    (('przedmioty_amunicja.png', 5, 1, 0, 0), 'Ładunki śrutu', 'AMUNICJA', 'Do obrzyna i samopału. Limit: 24.'),
    (('przedmioty_amunicja.png', 5, 1, 1, 0), 'Olej do kadzielnicy', 'AMUNICJA', 'Paliwo Kadzielnicy. Limit: 100.'),
    (('przedmioty_amunicja.png', 5, 1, 2, 0), 'Laski dynamitu', 'AMUNICJA', 'Do rzutu. Limit: 10.'),
    (('przedmioty.png', 5, 1, 3, 0), 'Igły', 'MAGIA (POCISK)', 'Zielone igły to pocisk Twojego czaru (klawisz F). Kosztują manę, a mana wraca za zabijanie wrogów.'),
    (('przedmioty.png', 5, 1, 4, 0), 'Święty ogień', 'MAGIA (POCISK)', 'Kula płomienia: czar Księdza (od trzeciego stopnia Arkan także Weterana).'),
    (('przedmioty_amunicja.png', 5, 1, 4, 0), 'Czaszka furii', 'WZMOCNIENIE', 'Przez 25 sekund zadajesz podwójne obrażenia. Na ekranie widać odliczanie „FURIA”.'),
    (('przedmioty.png', 5, 1, 2, 0), 'Klucz żelazny', 'KLUCZ', 'Otwiera drzwi z żelaznym zamkiem. Poza nim są klucze kościane i mosiężne (np. klucz dzwonnika).'),
    (('przedmioty_amunicja.png', 5, 1, 3, 0), 'Kościany klucz', 'KLUCZ', 'Klucz z żółtej kości z główką czaszki. Otwiera drzwi z kościanym zamkiem.'),
    (('przedmioty_rekwizyty.png', 5, 1, 0, 0), 'Kartka', 'WSKAZÓWKA', 'Naciśnij „Użyj” przy kartce, aby ją przeczytać. Zawiera wskazówki do zagadek.'),
    (('przedmioty_rekwizyty.png', 5, 1, 1, 0), 'Księga', 'WSKAZÓWKA', 'Księga rachunkowa. Tak samo jak kartkę, czytasz ją klawiszem „Użyj”.')]
for img, n, tag, tx in I: story.append(card_row(img, n, tag, tx, 30 * mm, 24 * mm))
story.append(PageBreak())

# ---- Arkana
story += [Paragraph('Rozwój postaci', H1),
          Paragraph('Po każdym poziomie dostajesz punkty ulepszeń i wydajesz je na specjalnym ekranie. Ulepszenia zostają z Tobą do końca kampanii.', P), Spacer(1, 3 * mm),
          table([['Ulepszenie', 'Efekt', 'Maks.'],
                 ['Krzepa', '+15 do maksymalnego życia za każdy poziom (i leczenie)', '5'],
                 ['Moc', '+20 do maksymalnej many za każdy poziom (i +20 many)', '5'],
                 ['Arkana', 'potężniejszy czar: więcej igieł (Weteran, Wiedźma, Pustelnik; Weteran i Pustelnik od 3 stopnia dostają też kulę ognia), a Ksiądz dostaje dodatkowe kule na boki', '3'],
                 ['Skupienie', 'zdolność postaci ładuje się o 4 s krócej za każdy poziom (bazowo 30 s)', '5'],
                 ['Siła ognia', '+10% zadawanych obrażeń za każdy poziom', '5']], [38 * mm, 112 * mm, 20 * mm]),
          Spacer(1, 6 * mm), Paragraph('Magia', H2),
          Paragraph('Klawisz F (pad: Y) rzuca czar lewą ręką. Kosztuje manę. Mana wraca za zabijanie wrogów: +5 za broń palną lub magię, +20 za broń do walki wręcz.', P),
          pic(('dlon_magia.png', 1, 1, 0, 0), 120 * mm, 60 * mm), PageBreak()]

# ---- wrogowie
story += [Paragraph('Wrogowie', H1), Paragraph('Liczby to punkty życia na poziomie bazowym. Obrażenia zadawane Tobie zależą od poziomu trudności (łatwy ×1,5, normalny ×1,8, trudny ×2,1).', P), Spacer(1, 3 * mm)]
E = [
    ('kultysta', 'Kultysta', 'ŻYCIE 50 · STRZELEC', 'Zwykły żołnierz kultu w czerwonej szacie. Strzela z pistoletu z dystansu, więc wykorzystuj osłony. Po śmierci często zostawia apteczkę lub amunicję.'),
    ('pasazer', 'Pasażer', 'ŻYCIE 40 · WALKA WRĘCZ', 'Opętany podróżny z walizką. Szybko podbiega i bije walizką. Słaby, ale groźny w grupie.'),
    ('konduktor', 'Konduktor', 'ŻYCIE 450 · MINIBOSS', 'Wysoki, blady zarządca wagonów w granatowym mundurze. Strzela z ciężkiego rewolweru seriami. Pierwsze poważne starcie; jego śmierć otwiera drogę naprzód.'),
    ('wisielec', 'Wisielec', 'ŻYCIE 70 · WALKA WRĘCZ', 'Wskrzeszony powieszony o długich rękach. Uderza z większej odległości, niż się spodziewasz.'),
    ('pies', 'Pies', 'ŻYCIE 35 · SZYBKI', 'Obdarty ze skóry ogar. Bardzo szybki, rzuca się na Ciebie z wyskoku. Zabijaj go, zanim dopadnie.'),
    ('topielec', 'Topielec', 'ŻYCIE 110 · WALKA WRĘCZ', 'Wyłowiony z bagien kolejarz z rdzewiejącym bosakiem. Wolny, ale wytrzymały i boleśnie bije.'),
    ('placzka', 'Płaczka', 'ŻYCIE 60 · MAGIA', 'Zjawa w podartej sukni żałobnej. Jej krzyk rani z odległości, odrzuca i trzęsie ekranem.'),
    ('mimik', 'Mimik', 'ŻYCIE 130 · ZASADZKA', 'Skrzynia, która ożyła. Udaje zwykły przedmiot, a gdy podejdziesz, budzi się i skacze na Ciebie. Szybki i wytrzymały.'),
    ('cien', 'Cień', 'ŻYCIE 55 · MAGIA', 'Półprzezroczysta sylwetka z dymu. Znika, teleportuje się za Twoje plecy i uderza.'),
    ('chirurg', 'Chirurg', 'ŻYCIE 120 · RZUCANIE', 'Szpitalny asystent z kolekcją skalpeli. Rzuca je parami albo zarzuca hak.'),
    ('kosciotrup', 'Kościotrup', 'ŻYCIE 70 · MAGIA', 'Szkielet w zgniłym garniturze, trzymający własną czaszkę. Rzuca nią w Ciebie. Spotkasz go w katakumbach.'),
    ('rzeznik', 'Rzeźnik', 'ŻYCIE 800 · MINIBOSS', 'Ogromny kat z hakiem na łańcuchu i ciężkim tasakiem. Rzuca tasakami z dystansu, a z bliska zadaje potężne ciosy. Dobry cel dla Kołkownicy i dynamitu.')]
for k, n, tag, tx in E: story.append(card_row((f'{k}_chod.png', 4, 5, 0, 0), n, tag, tx, 30 * mm, 38 * mm))
story += [PageBreak(), Paragraph('Bossowie', H1), Paragraph('Każdy rozdział kończy się walką z bossem. Stój w ruchu, bo ich pociski i fale uderzeniowe karzą bezczynność.', P), Spacer(1, 3 * mm)]
B = [
    ('grabarz', 'Grabarz', 'ŻYCIE 900 · CMENTARZ', 'Ogromny, przygarbiony strażnik cmentarza z rdzewiejącą łopatą. Rzuca grudami ziemi w trzech kierunkach, a z bliska uderza łopatą. Jego śmierć otwiera pieczęć.'),
    ('zawiadowca', 'Zawiadowca stacji', 'ŻYCIE 1400 · STACJA', 'Nadzorca w czarnym płaszczu kolejowym i czerwonej czapce. Strzela seriami, a przy utracie życia (3/4, 1/2 i 1/4) gwiżdże i wzywa trzech Topielców.'),
    ('dzwonnik', 'Dzwonnik', 'ŻYCIE 1500 · KATEDRA', 'Zgarbiony olbrzym z wrośniętym w plecy ogromnym dzwonem. Uderza falą dźwięku we wszystkich kierunkach i wzywa trzy Cienie.'),
    ('burmistrz', 'Burmistrz', 'ŻYCIE 1100 · RYNEK', 'Korpulentny gospodarz miasta z podwójnym śrutownikiem. Strzela dwoma salwami śrutu z rzędu i wzywa trzech kultystów.'),
    ('doktor', 'Doktor Łazarz', 'ŻYCIE 1300 · SZPITAL', 'Wychudzony chirurg w fartuchu pozszywanym z łat cudzej skóry. Rzuca wachlarzem skalpeli lub hakiem i wzywa dwóch Chirurgów.'),
    ('kolos', 'Kościany Kolos', 'ŻYCIE 1700 · KATAKUMBY', 'Gigantyczny stwór z setek kości. Wystrzeliwuje wachlarz odłamków kości, wywołuje falę uderzeniową i przywołuje trzech Kościotrupów.'),
    ('pasterz', 'Szary Pasterz', 'ŻYCIE 3200 · FINAŁ', 'Ostateczne zło w popielatej szacie z kościanym kosturem. Walka ma fazy: odłamki kości, fale uderzeniowe, teleportacja za plecy gracza, czaszki i wezwani pomocnicy.')]
for k, n, tag, tx in B: story.append(card_row((f'{k}_chod.png', 4, 5, 0, 0), n, tag, tx, 38 * mm, 48 * mm))
story += [PageBreak(), Paragraph('Wskazówki', H1)]
for t in ['Zacznij od zwiadu: większość poziomów ma 2–3 sekrety w niszach, za pękniętymi ścianami lub za zwodniczą ścianą. Warto je znaleźć, bo często dają amunicję i apteczki.',
          'Strzelaj z tego, czego masz najwięcej, i zostaw trochę amunicji na bossa.',
          'Walcz wręcz, kiedy możesz: zabójstwo bronią do walki wręcz daje 20 many, strzałem tylko 5.',
          'Wiedźma: celuj zdolnością w zwykłego wroga. Na bossów nie zadziała.',
          'Dynamit rani także Ciebie. Rzucaj z odległości przynajmniej kilku kroków.',
          'Stuknij „Użyj” przy każdej kartce. To często jedyna wskazówka do zagadki.',
          'Gra aktualizuje się sama przy uruchomieniu, jeśli masz internet.']:
    story.append(Paragraph('• ' + t, sty('li2', leftIndent=10, firstLineIndent=-8, spaceAfter=4)))
story += [Spacer(1, 10 * mm), Paragraph('Powodzenia. Miasto czeka.', CEN), Spacer(1, 4 * mm), Paragraph('Stworzył: Grzesiek Ścibior. Testy: Tymek Chrobak, Miłosz Pawlak, Zosia Ścibior, Emilka Pawlak.', CEN)]

doc = BaseDocTemplate(OUT, pagesize=A4, title='Popielna Msza: instrukcja', author='Popielna Msza')
fr = Frame(20 * mm, 20 * mm, W - 40 * mm, H - 40 * mm, id='f', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='cover', frames=[fr], onPage=cover_bg), PageTemplate(id='body', frames=[fr], onPage=page_bg)])
os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.build(story)
print('ok', OUT, os.path.getsize(OUT))
