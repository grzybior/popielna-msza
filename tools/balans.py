# Zestawienie: ile zdrowia mają wrogowie na mapie vs ile amunicji i apteczek jest do zebrania (poziom trudności = numer 2,3,4).
import json
D = json.load(open('tmp_mapdata.json'))
FOE = {15000: ('kultysta', 50), 15004: ('pasażer', 40), 15005: ('konduktor', 450), 15009: ('wisielec', 70), 15010: ('pies', 35), 15011: ('grabarz', 1800), 15028: ('rzeźnik', 800),
       15035: ('topielec', 110), 15036: ('zawiadowca', 1400), 15037: ('płaczka', 60), 15038: ('mimik', 130), 15039: ('cień', 55), 15040: ('chirurg', 120), 15041: ('dzwonnik', 1500),
       15042: ('burmistrz', 1100), 15043: ('doktor', 1300), 15044: ('kościotrup', 70), 15045: ('kolos', 1700), 15046: ('pasterz', 3200)}
SPOTS = [15000, 15004, 15005, 15009, 15010, 15011, 15028, 15035, 15036, 15037, 15038, 15039, 15040, 15041, 15042, 15043, 15044, 15045, 15046]
MOB = ['k', 'p', 'c', 'w', 'd', 'g', 'r', 't', 'z', 'l', 'm', 's', 'h', 'b', 'y', 'j', 'n', 'o', 'x']
IDX = {'k': 15000, 'p': 15004, 'c': 15005, 'w': 15009, 'd': 15010, 'g': 15011, 'r': 15028, 't': 15035, 'z': 15036, 'l': 15037, 'm': 15038, 's': 15039, 'h': 15040, 'b': 15041, 'y': 15042, 'j': 15043, 'n': 15044, 'o': 15045, 'x': 15046}
ORDER = ['MAP01', 'MAP02', 'MAP04', 'MAP05', 'MAP06', 'MAP07', 'MAP08', 'MAP09', 'MAP10', 'MAP11']
# średnie obrażenia na jednostkę amunicji przy realistycznej celności
PER = {'rounds': 44 * .7, 'shells': 112 * .45, 'oil': 2.2 * 6 * .5, 'dyna': 150 * .6}
print('mapa   trud  wrogów  HP_wrogów(bez bossa)  boss | apteczki(+HP) | naboje śrut olej dyn | budżet_obrażeń | HP/budżet')
tot = {}
for k in ORDER:
    for sk in (2, 3, 4):
        n = hp = bh = med = r = s = o = d = 0
        for t in D[k]['things']:
            if sk not in t[4]: continue
            typ = t[2]
            if typ == 15012: typ = IDX[MOB[t[5][1]]]
            if typ in FOE:
                n += 1; h = FOE[typ][1]
                if h >= 800: bh += h
                else: hp += h
            med += typ == 15001; r += typ == 15002; s += typ == 15003; o += typ == 15049; d += typ == 15020
        bud = r * 10 * PER['rounds'] + s * 6 * PER['shells'] + o * 20 * PER['oil'] + d * 3 * PER['dyna']
        print(f'{k}  {sk}  {n:5d}  {hp:6d}  {bh:5d} | {med:3d} (+{med*25:4d}) | {r:3d} {s:3d} {o:3d} {d:3d} | {int(bud):6d} | {hp/max(bud,1):.2f}')

# ---- podsumowanie kampanii: zasoby vs potrzeby, per poziom trudności ----
# zalozenia: obrazenia gracza wg danych z gry: 46 zabic -> 128 obrazen przy mnozniku 1.0 => 2.78/zabicie, teraz mnoznik 1.5/1.8/2.1 (latwy/normalny/trudny)
# boss: dodatkowo ~120 obrazen * mnoznik. Apteczka = 25 HP. Amunicja: PER (realna celnosc), tylko bron palna (walka wręcz i mana to zapas ponad to).
print('\n=== KAMPANIA (suma MAP01-MAP11, bez dodatkowych sekretów) ===')
print('trud   wrogów  HP_wr  HP_boss | budżet_obr  zapas(x)  | apteczki HP | spodz. obrażenia  zapas HP(x)')
for sk, mult, nm in ((2, 1.5, 'latwy'), (3, 1.8, 'normalny'), (4, 2.1, 'trudny')):
    N = HP = BH = MED = 0; BUD = 0.0; NB = 0
    for k in ORDER:
        for t in D[k]['things']:
            if sk not in t[4]: continue
            typ = t[2]
            if typ == 15012: typ = IDX[MOB[t[5][1]]]
            if typ in FOE:
                N += 1; h = FOE[typ][1]
                if h >= 800: BH += h; NB += 1
                else: HP += h
            MED += typ == 15001
            BUD += (typ == 15002) * 10 * PER['rounds'] + (typ == 15003) * 6 * PER['shells'] + (typ == 15049) * 20 * PER['oil'] + (typ == 15020) * 3 * PER['dyna']
    dmg = (N - NB) * 2.78 * mult + NB * 120 * mult
    print(f'{nm:9s} {N:5d} {HP:6d} {BH:6d} | {int(BUD):8d}  {BUD/(HP+BH):5.2f}   | {MED:3d} ({MED*25:5d}) | {int(dmg):8d}      {MED*25/dmg:5.2f}')
