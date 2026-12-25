#!/usr/bin/env python3
"""Eksport tekstów gry do promptu dla Gemini oraz import przeredagowanych tekstów.
  python3 tools/teksty.py eksport   -> out/teksty_prompt.md  (+ out/teksty_zrodlo.json)
  python3 tools/teksty.py import plik.txt  -> podmienia teksty w źródłach (linie 'ID | nowy tekst')
"""
import ast, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
PL = re.compile(r'[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]')
SKIP_RE = re.compile(r'(=|^PM[A-Z_]|^pm_|\.png|\.wav|\.ogg|\.jpg|/|\\|^[A-Za-z0-9_.\-]+$|%s %s|PMSTAT|ZGON %s|CAPTURED)')
NOEDIT = {'Anna Brzoza', 'Marta Wilk', 'Jan Kowal', 'Popielna Msza', 'POPIELNA MSZA', 'Rok 1928'}
def looks_text(s):
    if len(s.strip()) < 2 or SKIP_RE.search(s): return False
    if PL.search(s): return True
    if re.search(r'[{};<>\[\]]', s) or s in NOEDIT: return False
    if ' ' in s and re.match(r'[A-ZĄĆĘŁŃÓŚŹŻ%]', s): return True
    return bool(re.fullmatch(r'[A-ZĄĆĘŁŃÓŚŹŻ][A-Za-ząćęłńóśźż]{3,}|[A-ZĄĆĘŁŃÓŚŹŻ]{2,}', s)) and s not in ('NULL', 'None', 'TRUE', 'FALSE')
def zs_strings(path):
    t = open(path, encoding='utf8').read(); out = []; i = 0; n = len(t)
    while i < n:
        c = t[i]
        if t.startswith('//', i):
            i = t.find('\n', i); i = n if i < 0 else i; continue
        if c == '"':
            j = i + 1
            while j < n and t[j] != '"':
                j += 2 if t[j] == '\\' else 1
            out.append((i + 1, j, t[i + 1:j])); i = j + 1; continue
        i += 1
    return out
def collect():
    items = []; seen = set()
    files = ['src/zscript.txt', 'src/mapinfo.txt', 'src/menudef.txt', 'src/lockdefs.txt', 'src/keyconf.txt', 'src/language.txt']
    for f in files:
        if not os.path.exists(f): continue
        if f.endswith('zscript.txt'):
            for a, b, s in zs_strings(f):
                if looks_text(s) and (f, s) not in seen: seen.add((f, s)); items.append((f, s))
        else:
            for m in re.finditer(r'"([^"\n]+)"', open(f, encoding='utf8').read()):
                s = m.group(1)
                if looks_text(s) and (f, s) not in seen: seen.add((f, s)); items.append((f, s))
    for f in sorted(glob.glob('map_*.py')) + ['maps.py', 'build.py']:
        tree = ast.parse(open(f, encoding='utf8').read())
        doc = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body and isinstance(node.body[0], ast.Expr) and isinstance(getattr(node.body[0], 'value', None), ast.Constant):
                doc.add(id(node.body[0].value))
        for node in ast.walk(tree):
            if id(node) in doc: continue
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                s = node.value
                if looks_text(s) and (f, s) not in seen: seen.add((f, s)); items.append((f, s))
    return items
CONTEXT = {'zscript': 'gra', 'mapinfo': 'nazwy poziomów', 'menudef': 'menu', 'lockdefs': 'komunikaty zamków', 'keyconf': 'nazwy klawiszy',
           'map_': 'poziom', 'maps.py': 'poziomy: napisy', 'build.py': 'grafiki: napisy na teksturach'}
def ctx(f):
    for k, v in CONTEXT.items():
        if k in f: return f'{os.path.basename(f)} ({v})'
    return f
STYLE = """Jesteś redaktorem polskich tekstów do retro horroru FPS „Popielna Msza” (rok 1928, nocny pociąg zatrzymuje się w miasteczku, którego nie ma na mapie, kult Szarego Pasterza, cmentarz, bagna, szpital, katakumby, katedra; klimat Blooda i Hexena: ponury, makabryczny, z czarnym humorem, okultystyczny, język lekko archaiczny, jak z gazet i dokumentów z lat 20.).

ZADANIE: przeredaguj poniższe teksty tak, żeby były bardziej klimatyczne, zwięzłe i brzmiały naturalnie po polsku. Obecne są suche i „czerstwe”.

ZASADY (BARDZO WAŻNE, bo teksty wracają do gry automatycznie):
1. Zwróć wynik w tym samym formacie, jedna pozycja w jednej linii: `ID | nowy tekst`. Zachowaj identyczne ID. Nie dodawaj, nie usuwaj i nie łącz pozycji. Żadnych nagłówków ani komentarzy poza listą. Całą odpowiedź podaj w jednym bloku kodu, żebym mógł ją skopiować.
2. Nie używaj znaku `|` ani prostych cudzysłowów `"` i `'` w nowym tekście. Jeśli trzeba, używaj polskich cudzysłowów „ ”. Zachowaj `\\n` (znak nowej linii) tam, gdzie jest w oryginale.
3. Zachowaj dokładnie znaczniki formatowania: `%d`, `%s`, `%o`, `%%`, `\\c[...]` oraz liczby i ich kolejność.
4. Zachowaj wskazówki do zagadek i fakty fabularne (imiona, daty, liczby, miejsca, który klucz otwiera co, co trzeba zrobić). Możesz zmienić styl, nie sens. Jeśli oryginał podaje instrukcję (np. „Pokonaj Grabarza”), nowy tekst nadal musi ją czytelnie przekazywać.
5. Długość: nie więcej niż ok. 120% oryginału dla komunikatów na ekranie (HUD, komunikaty, menu: krótko!). Kartki, księgi i teksty fabularne mogą być dłuższe, maksymalnie 150%.
6. Epitafia (zaczynają się od `%o`, to imię gracza) mają zostać krótkie, złośliwe, w 3. osobie.
7. Nie zmieniaj nazw własnych: Szary Pasterz, Grabarz, Zawiadowca, Konduktor, Rzeźnik, Dzwonnik, Burmistrz, Doktor Łazarz, Kościany Kolos, Popielna Msza, Holloway. Nazwy postaci (Weteran, Wiedźma, Ksiądz, Szalony Pustelnik) też zostają. Nazwiska zmarłych w Księdze pogrzebów (Anna Brzoza, Marta Wilk, Jan Kowal) muszą zostać w tej samej formie i kolejności, bo to rozwiązanie zagadki.
8. Jeśli tekst jest już dobry, przepisz go bez zmian.

Oto lista (`ID | kontekst | tekst`). W odpowiedzi podaj tylko `ID | nowy tekst`:
"""
def eksport():
    items = collect(); os.makedirs('out', exist_ok=True)
    meta = {}; lines = []
    for k, (f, s) in enumerate(items, 1):
        i = f'T{k:03d}'; meta[i] = {'plik': f, 'tekst': s}
        lines.append(f'{i} | {ctx(f)} | {s}')
    open('out/teksty_zrodlo.json', 'w', encoding='utf8').write(json.dumps(meta, ensure_ascii=False, indent=1))
    open('out/teksty_prompt.md', 'w', encoding='utf8').write(STYLE + '\n'.join(lines) + '\n')
    print(len(items), 'pozycji,', sum(len(s) for _, s in items), 'znaków')
def importuj(path):
    meta = json.load(open('out/teksty_zrodlo.json', encoding='utf8')); n = 0; bad = []
    new = {}
    for l in open(path, encoding='utf8'):
        m = re.match(r'\s*(T\d{3})\s*\|\s*(.*?)\s*$', l)
        if m and m.group(1) in meta: new[m.group(1)] = m.group(2)
    cache = {}
    for i, t in new.items():
        old = meta[i]['tekst']; f = meta[i]['plik']
        if t == old: continue
        miss = [tok for tok in re.findall(r'%[a-z%]|\\c\[[^\]]*\]', old) if tok not in t]
        if miss: bad.append((i, 'brak ' + miss[0])); continue
        src = cache.get(f) or open(f, encoding='utf8').read()
        if f.endswith('.py'):
            q = "'" if ("'" + old + "'") in src else '"'
            if (q + old + q) not in src: bad.append((i, 'nie znaleziono w źródle')); continue
            src = src.replace(q + old + q, q + t.replace(q, '\\' + q) + q)
        else:
            if ('"' + old + '"') not in src: bad.append((i, 'nie znaleziono w źródle')); continue
            src = src.replace('"' + old + '"', '"' + t + '"')
        cache[f] = src; n += 1
    for f, src in cache.items(): open(f, 'w', encoding='utf8').write(src)
    print('podmieniono', n, 'pominięto', len(bad)); [print(' ', b) for b in bad]
if __name__ == '__main__':
    if sys.argv[1:2] == ['eksport']: eksport()
    elif sys.argv[1:2] == ['import']: importuj(sys.argv[2])
    else: print(__doc__)
