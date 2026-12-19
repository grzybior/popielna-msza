# Zestawienie: ile zdrowia mają wrogowie na mapie vs ile amunicji i apteczek jest do zebrania (poziom trudności = numer 2,3,4).
import json
D = json.load(open('tmp_mapdata.json'))
FOE = {15000: ('kultysta', 50), 15004: ('pasażer', 40), 15005: ('konduktor', 450), 15009: ('wisielec', 70), 15010: ('pies', 35), 15011: ('grabarz', 900), 15028: ('rzeźnik', 800),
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
