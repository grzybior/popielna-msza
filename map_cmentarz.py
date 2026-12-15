# ----- MAP04: cmentarz (wykonywane z maps.py) -----
BELL, HANGED, DOG, DIGGER, SPOT, TRIG, HAND = 15008, 15009, 15010, 15011, 15012, 15013, 15014
CRACK, BONEKEY, BRASSKEY, SHOTGUN, DYNAMITE, DYNA, FURY, FORK = 15015, 15016, 15017, 15018, 15019, 15020, 15021, 15022
TREE, CROSS, ANGEL, LANTERN, CANDLES = 15023, 15024, 15025, 15026, 15027
MOB = {'k': 0, 'p': 1, 'c': 2, 'w': 3, 'd': 4}          # kultysta, pasażer, konduktor, wisielec, pies
FIXED = {'k': CULT, 'p': PASS, 'c': BOSS, 'w': HANGED, 'd': DOG}
ALL = (1, 2, 3, 4, 5)
m = Map()

def put(code, x, y, sk=ALL, angle=180): m.add(FIXED[code], x, y, angle, sk)
def foes(code, pts, sk=ALL):
    for x, y in pts: put(code, x, y, sk)
def items(typ, pts, sk=ALL):
    for x, y in pts: m.add(typ, x, y, 0, sk)
def wave(n, trigger, spots, close=0, open_=0, sight=True):
    """Zasadzka: wejście w promień wyzwalacza przywołuje wrogów z listy (litera, x, y[, wysokość, poziomy])."""
    if trigger:
        x, y, r = trigger; m.add(TRIG, x, y, 0, ALL, (n, r//16, close, open_, 0 if sight else 1))
    for sp in spots:
        code, x, y = sp[:3]; drop = sp[3] if len(sp) > 3 else 0; sk = sp[4] if len(sp) > 4 else ALL
        m.add(SPOT, x, y, 180, sk, (n, MOB[code], drop//4))
def graves(x1, y1, x2, y2, dx, dy, base=0, skip=()):
    for gx in range(x1, x2, dx):
        for gy in range(y1, y2, dy):
            if any(a <= gx <= c and b <= gy <= d for a, b, c, d in skip): continue
            m.block(gx, gy, gx+56, gy+20, base + 36 + (gx*7+gy) % 3*10, 'PMSTONE', on='yard', light=128)

# 1. brama cmentarna
m.area(0, 0, 640, 640, 'yard', 144)
m.area(640, 256, 768, 384, 'yard', 136)
m.add(1, 96, 320, 0)
items(TREE, [(96, 96), (544, 544)]); items(LANTERN, [(600, 224), (600, 416)]); items(CANDLES, [(64, 576)])
items(MED, [(96, 544)]); items(ROUNDS, [(128, 544)]); items(SHELLS, [(544, 96)])
foes('p', [(512, 320)])
# sekret 4: pusty grób
m.door_y(640, 320, 384, kind='secret', wall='PMBRICK')
m.area(256, 720, 448, 912, 'chapel', 96, secret=True)
m.block(328, 816, 376, 896, 24, 'PMSTONE', on='chapel')
items(CANDLES, [(288, 872), (416, 872)]); items(FURY, [(352, 776)]); items(MED, [(288, 752), (416, 752)])

# 2. główna aleja
m.area(768, 128, 3072, 640, 'yard', 136)
for gx in (1008, 1488, 1968, 2448, 2832):
    items(LANTERN, [(gx, 184), (gx, 584)])
for gx in (1232, 1712, 2352, 2672):
    m.block(gx, 232, gx+48, 280, 128, 'PMSTONE', on='yard', light=128); m.block(gx, 488, gx+48, 536, 128, 'PMSTONE', on='yard', light=128)
items(ANGEL, [(2960, 224), (2960, 544)])
foes('p', [(1100, 300), (1400, 480), (1900, 340)]); foes('k', [(1650, 420), (2200, 300), (2250, 500)])
foes('k', [(2600, 384)], NORMAL)
items(MED, [(816, 176), (2040, 600)]); items(ROUNDS, [(1560, 160), (2540, 384)]); items(SHELLS, [(816, 600)])
wave(1, (1800, 384, 224), [('d', 2500, 200), ('d', 2560, 560), ('d', 900, 560, 0, NORMAL), ('w', 1800, 384, 200)])
wave(2, (2760, 384, 192), [('k', 2960, 320), ('k', 2960, 448), ('p', 2400, 384), ('k', 2200, 180, 0, NORMAL), ('p', 2500, 580, 0, HARD)])

# 3. stare groby
m.area(768, -1280, 2304, 0, 'yard', 112)
m.area(1024, 0, 1216, 128, 'yard', 120); m.area(1984, 0, 2112, 128, 'yard', 120)
graves(896, -1100, 2200, -100, 208, 176, skip=((1440, -700, 1700, -500), (1800, -400, 2000, -100)))
items(TREE, [(820, -60), (820, -1220), (2250, -60), (2250, -1220), (1570, -600)])
items(HAND, [(1000, -990), (1216, -810), (1420, -640), (1840, -460), (1216, -300), (1630, -990), (2050, -810), (1000, -460)])
foes('p', [(1080, -200), (1300, -450), (1900, -200), (2150, -640), (1500, -1150)])
foes('k', [(840, -900), (1720, -820), (2180, -1050), (1100, -1150)])
foes('d', [(1550, -300), (2000, -1000)]); foes('p', [(900, -500), (1760, -1180)], NORMAL); foes('k', [(2220, -300)], HARD)
items(MED, [(820, -640), (2250, -900)]); items(SHELLS, [(1500, -60), (840, -1100)]); items(ROUNDS, [(2250, -200), (1000, -1230)])
items(FORK, [(1570, -520)])
wave(3, (1568, -660, 224), [('d', 900, -250), ('d', 2150, -250), ('d', 900, -1050), ('d', 2150, -1050),
                            ('w', 1568, -820, 220), ('p', 1100, -640, 0, NORMAL), ('p', 2050, -640, 0, HARD)], sight=False)

# 4. kaplica św. Anny: dzwon pierwszy
m.door_y(-1360, 1504, 1568, wall='PMBRICK')
m.area(1280, -1872, 1792, -1360, 'chapel', 144)
for by in (-1488, -1600):
    m.block(1328, by, 1440, by+28, 28, 'PMSEAT', on='chapel'); m.block(1632, by, 1744, by+28, 28, 'PMSEAT', on='chapel')
m.add(BELL, 1536, -1776, 90, ALL, (11,))
items(CANDLES, [(1440, -1824), (1632, -1824)]); items(SHOTGUN, [(1340, -1810)]); items(SHELLS, [(1730, -1810), (1730, -1760)])
foes('k', [(1360, -1700), (1710, -1700)])
wave(11, None, [('w', 1420, -1540, 40), ('w', 1650, -1540, 40), ('p', 1536, -1420), ('k', 1360, -1420),
                ('k', 1710, -1420, 0, NORMAL), ('d', 1100, -1200), ('d', 2000, -1200)])

# 5. stróżówka grabarza: klucz kościany
m.door_x(688, -768, -704, wall='PMBRICK')
m.area(240, -960, 688, -512, 'chapel', 128, wall='PMWOOD')
m.block(432, -960, 448, -792, 144, 'PMWOOD', on='chapel'); m.block(432, -680, 448, -512, 144, 'PMWOOD', on='chapel')
m.block(544, -620, 640, -560, 40, 'PMCRATE', on='chapel'); m.block(288, -900, 352, -860, 32, 'PMCRATE', on='chapel')
items(BONEKEY, [(296, -736)]); items(CANDLES, [(280, -560)]); items(MED, [(640, -912)]); items(SHELLS, [(290, -640), (330, -640)])
foes('c', [(340, -800)]); foes('k', [(600, -840)])
wave(4, (330, -736, 80), [('p', 520, -880), ('p', 600, -720), ('k', 380, -580), ('d', 860, -736), ('d', 900, -840, 0, NORMAL),
                          ('k', 1000, -640), ('w', 560, -740, 60)], sight=False)
# sekret 1: skrytka za regałem
m.door_x(160, -768, -704, kind='secret', wall='PMWOOD')
m.area(-32, -832, 160, -640, 'chapel', 112, wall='PMWOOD', secret=True)
items(DYNA, [(40, -780), (40, -692)]); items(MED, [(100, -792)]); items(ROUNDS, [(100, -680)])

# 6. górny taras (piętro wyżej)
UP = 96
m.stairs_y(640, 1152, 1344, 0, UP, 320); m.stairs_y(640, 2048, 2240, 0, UP, 320)
m.area(768, 832, 2304, 1920, 'yard', 136, floor=UP, ceil=320)
graves(880, 1104, 2200, 1780, 224, 192, base=UP, skip=((1360, 1280, 1700, 1600),))
m.block(1440, 1360, 1632, 1520, 176, 'PMSTONE', on='yard')     # pomnik na środku
items(ANGEL, [(1536, 1590), (1536, 1290)]); items(TREE, [(820, 1860), (2250, 1860), (820, 890), (2250, 890)])
items(HAND, [(1040, 1200), (1264, 1400), (1936, 1200), (2090, 1580)])
foes('k', [(1000, 900), (1700, 900), (2150, 1150), (850, 1720), (1800, 1860)])
foes('p', [(1250, 1000), (1900, 1500), (1100, 1860)]); foes('w', [(1330, 1650), (1780, 1380)])
foes('k', [(2200, 1500), (850, 1150)], NORMAL); foes('d', [(1600, 1000)], HARD)
items(MED, [(816, 1000), (2250, 1000)]); items(ROUNDS, [(1200, 900), (1650, 1750)]); items(SHELLS, [(2150, 860), (840, 1500)])
items(DYNA, [(1760, 880)])
wave(5, (1536, 1180, 208), [('d', 850, 960), ('d', 2220, 960), ('w', 1400, 1200, 180), ('w', 1700, 1200, 180),
                            ('k', 900, 1860), ('k', 2200, 1780), ('p', 1400, 1860), ('p', 1700, 1860, 0, NORMAL),
                            ('c', 1536, 1780, 0, HARD)])
# mauzolea
for i, (mx, door) in enumerate(((832, 896), (1344, 1472), (1856, 1984))):
    m.door_y(1920, door, door+64, floor=UP, wall='PMBRICK')
    m.area(mx, 2000, mx+320, 2320, 'chapel', 104, wall='PMCRYPT', floor=UP, ceil=UP+128)
    items(CANDLES, [(mx+40, 2280), (mx+280, 2280)])
m.block(960, 2200, 1024, 2264, UP+40, 'PMSTONE', on='yard')
items(DYNAMITE, [(940, 2130)]); items(DYNA, [(880, 2040), (1100, 2040)])
foes('k', [(880, 2180), (1100, 2180)])
items(BRASSKEY, [(1504, 2250)]); foes('c', [(1504, 2150)]); items(MED, [(1380, 2040), (1620, 2040)])
wave(6, (1504, 2180, 96), [('w', 1400, 2120, 30), ('w', 1610, 2120, 30), ('k', 1504, 1840), ('k', 1300, 1860),
                           ('p', 1700, 1840), ('d', 1000, 1750), ('d', 2000, 1750), ('k', 850, 1400, 0, NORMAL),
                           ('k', 2200, 1400, 0, HARD)], sight=False)
items(SHELLS, [(1900, 2040), (2130, 2040)]); foes('w', [(2016, 2160)])
# sekret 2: pęknięta ściana w trzecim mauzoleum
m.door_y(2320, 1984, 2048, kind='crack', floor=UP, wall='PMCRYPT', tag=20)
m.add(CRACK, 2016, 2338, 0, ALL, (20,))
m.area(1920, 2400, 2112, 2608, 'chapel', 112, wall='PMCRYPT', floor=UP, ceil=UP+112, secret=True)
items(FURY, [(2016, 2560)]); items(MED, [(1960, 2450), (2072, 2450)]); items(DYNA, [(1960, 2560), (2072, 2560)])
# sekret 5: furtka na końcu tarasu
m.door_x(2304, 1664, 1728, kind='secret', floor=UP, wall='PMBRICK')
m.area(2384, 1600, 2640, 1792, 'chapel', 112, floor=UP, ceil=UP+112, secret=True)
items(SHELLS, [(2420, 1640), (2420, 1750)]); items(ROUNDS, [(2600, 1640), (2600, 1750)]); items(MED, [(2600, 1696)]); foes('c', [(2500, 1696)], HARD)

# 7. kaplica dzwonnika: dzwon trzeci (klucz mosiężny)
m.door_x(688, 1280, 1344, kind='lock', floor=UP, wall='PMBRICK', lock=3)
m.area(176, 1056, 688, 1600, 'chapel', 128, floor=UP, ceil=UP+160)
for px, py in ((272, 1152), (528, 1152), (272, 1456), (528, 1456)):
    m.block(px, py, px+48, py+48, UP+160, 'PMSTONE', on='chapel')
m.add(BELL, 240, 1328, 0, ALL, (13,))
items(CANDLES, [(216, 1232), (216, 1424)]); items(MED, [(216, 1100), (216, 1560)]); items(SHELLS, [(600, 1100), (600, 1560)])
foes('w', [(400, 1240), (400, 1400)]); foes('c', [(350, 1328)])
wave(13, None, [('k', 600, 1180), ('k', 600, 1500), ('w', 420, 1100, 60), ('w', 420, 1550, 60), ('d', 850, 1250),
                ('d', 850, 1450), ('p', 1000, 1310), ('p', 1100, 1900, 0, NORMAL), ('c', 1200, 1310, 0, NORMAL)])

# 8. zejście i katakumby (klucz kościany)
m.stairs_x(2304, -704, -576, 0, -96, 320)
m.door_x(2496, -672, -608, kind='lock', floor=-96, wall='PMCRYPT', lock=2)
m.area(2576, -800, 3040, -448, 'crypt', 112)
for px in (2704, 2864):
    m.block(px, -720, px+32, -688, 24, 'PMCRYPT', on='crypt'); m.block(px, -576, px+32, -544, 24, 'PMCRYPT', on='crypt')
m.area(2752, -1216, 2880, -800, 'crypt', 80)
m.area(2496, -1856, 3392, -1216, 'crypt', 96)
for px in (2656, 2912, 3168):
    for py in (-1728, -1408):
        m.block(px, py, px+64, py+64, 24, 'PMCRYPT', on='crypt')
m.block(2784, -1584, 2976, -1520, -56, 'PMSTONE', on='crypt')     # sarkofag
m.area(3040, -672, 3456, -544, 'crypt', 80)
m.area(3456, -1600, 3904, -512, 'crypt', 96)
m.block(3584, -1344, 3776, -1280, 24, 'PMCRYPT', on='crypt'); m.block(3584, -896, 3776, -832, 24, 'PMCRYPT', on='crypt')
m.area(3392, -1536, 3456, -1408, 'crypt', 80)
foes('w', [(2640, -500), (2970, -750), (2620, -1300), (3300, -1650), (3840, -600)])
foes('k', [(3000, -620), (2816, -1000), (3250, -608), (3520, -1500), (3850, -1100)])
foes('d', [(2816, -1150), (3150, -1550), (3700, -700)]); foes('p', [(2560, -1800), (3330, -1280), (3520, -600)])
foes('w', [(3000, -1800)], NORMAL); foes('k', [(2600, -1500), (3800, -1500)], NORMAL); foes('c', [(3680, -1100)], HARD)
items(CANDLES, [(2620, -760), (2540, -1800), (3340, -1800), (3860, -1560), (3860, -560)])
items(MED, [(2620, -480), (2540, -1260), (3340, -1260), (3500, -560)]); items(SHELLS, [(2990, -490), (3000, -1650), (3850, -1400)])
items(ROUNDS, [(2816, -900), (3100, -1300), (3500, -1340)]); items(DYNA, [(2540, -1450), (3850, -800)])
wave(7, (2880, -1650, 224), [('w', 2780, -1400, 60), ('w', 3040, -1400, 60), ('w', 2780, -1760, 60), ('w', 3040, -1760, 60),
                             ('d', 2560, -1790), ('d', 3320, -1500), ('p', 2816, -1270), ('k', 3330, -1800, 0, NORMAL)], sight=False)
wave(8, (3650, -1100, 224), [('d', 3520, -760), ('d', 3840, -1450), ('w', 3680, -1180, 50), ('k', 3520, -900),
                             ('k', 3840, -1250), ('p', 3520, -1250), ('p', 3840, -900, 0, HARD)], sight=False)
# sekret 3: ukryta nisza w katakumbach
m.door_x(3904, -1088, -1024, kind='secret', floor=-96, wall='PMCRYPT')
m.area(3984, -1152, 4224, -960, 'crypt', 112, secret=True)
items(FURY, [(4170, -1056)]); items(MED, [(4040, -1110), (4040, -1000)]); items(DYNA, [(4180, -1110), (4180, -1000)])

# 9. kaplica podziemna: dzwon drugi, z niej skrót na stare groby
m.stairs_x(2384, -1664, -1536, 0, -96, 112, kind='chapel', wall='PMCRYPT')
m.area(1920, -1856, 2304, -1360, 'chapel', 128)
m.add(BELL, 2000, -1776, 45, ALL, (12,))
items(CANDLES, [(1960, -1400), (2260, -1400), (2260, -1810)]); items(SHELLS, [(1970, -1500)]); items(MED, [(2240, -1440)])
m.door_y(-1360, 2080, 2144, wall='PMBRICK')
m.door_x(2304, -1664, -1600, kind='bars', wall='PMCRYPT', tag=24)
wave(12, None, [('p', 2200, -1440), ('k', 2040, -1460), ('w', 2150, -1700, 40), ('d', 2620, -1600), ('d', 2620, -1500),
                ('w', 2000, -1150), ('k', 2200, -1150, 0, NORMAL)])

# 10. przedsionek krypty (krata otwiera się po trzech dzwonach)
m.door_x(3072, 320, 448, kind='gate', wall='PMBRICK')
m.area(3152, 192, 3664, 576, 'chapel', 128, wall='PMCRYPT')
for px in (3296, 3488):
    m.block(px, 256, px+40, 296, 144, 'PMSTONE', on='chapel'); m.block(px, 472, px+40, 512, 144, 'PMSTONE', on='chapel')
items(CANDLES, [(3190, 230), (3190, 540), (3620, 230), (3620, 540)])
items(MED, [(3230, 232), (3230, 536), (3560, 232)]); items(SHELLS, [(3390, 232), (3430, 232)]); items(ROUNDS, [(3390, 536), (3430, 536)])
items(DYNA, [(3560, 536)])
wave(14, (3300, 384, 128), [('w', 3420, 320, 40), ('w', 3420, 450, 40), ('d', 3600, 330), ('d', 3600, 440), ('p', 3250, 280), ('p', 3250, 490)], open_=22)

# 11. krypta grabarza
m.door_x(3664, 352, 416, kind='bars', wall='PMCRYPT', tag=22)
m.area(3744, -128, 4768, 896, 'chapel', 112, wall='PMCRYPT', ceil=192)
for px in (3936, 4512):
    for py in (64, 640):
        m.block(px, py, px+80, py+80, 192, 'PMSTONE', on='chapel')
m.block(4192, 352, 4320, 416, 40, 'PMSTONE', on='chapel')
items(CANDLES, [(3790, -80), (3790, 848), (4720, -80), (4720, 848)])
items(MED, [(3800, 0), (3800, 760), (4600, 0), (4600, 760)]); items(SHELLS, [(4100, -80), (4140, -80), (4100, 840), (4140, 840)])
items(ROUNDS, [(4400, -80), (4400, 840)]); items(DYNA, [(4260, 180), (4260, 600)])
m.add(TRIG, 3900, 384, 0, ALL, (15, 8, 22, 0, 1))          # krata zatrzaskuje się za graczem
m.add(SPOT, 4560, 384, 180, ALL, (15, 5, 0))              # grabarz
for code, x, y, sk in (('w', 4450, 150, ALL), ('w', 4450, 620, ALL), ('p', 4650, 100, ALL), ('p', 4650, 670, NORMAL)):
    m.add(SPOT, x, y, 180, sk, (15, MOB[code], 0))
wave(16, None, [('d', 3820, 100), ('d', 3820, 660), ('w', 4256, 100, 80), ('w', 4256, 660, 80), ('k', 4720, 300), ('k', 4720, 470),
                ('c', 3820, 384, 0, HARD)])
MOB['g'] = 5
# wyjście z pieczęcią
m.door_x(4768, 352, 416, kind='bars', wall='PMCRYPT', tag=23)
m.area(4848, 256, 5104, 512, 'chapel', 160, wall='PMCRYPT')
items(CANDLES, [(4890, 290), (4890, 478)]); items(MED, [(4980, 290)])
m.exit_x = 5104

# czy wszędzie da się dojść, w kolejności zdobywania kluczy
def reachable(keys, pts):
    ok = m.check_reach('MAP04', keys)
    return [p for p in pts if not ok(*p)]
kp = lambda typ: [(t[0], t[1]) for t in m.things if t[2] == typ]
assert not reachable((), kp(BONEKEY)), 'klucz kosciany nieosiagalny'
assert not reachable((), kp(BRASSKEY)), 'klucz mosiezny nieosiagalny'
assert reachable((), [(3000, -620)]), 'katakumby otwarte bez klucza'
assert reachable((2,), [(400, 1328)]), 'kaplica otwarta bez klucza'
bad = reachable((2, 3, 'open'), [(t[0], t[1]) for t in m.things])
assert not bad, ('nieosiagalne', bad)
foe = set(FIXED.values())
for sk in (2, 3, 4):
    n = sum(1 for t in m.things if sk in t[4] and (t[2] in foe or t[2] == SPOT))
    print('wrogowie, poziom', sk, ':', n)
m.write('MAP04')
