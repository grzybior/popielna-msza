# ----- MAP10: Katedra (wykonywane z maps.py) -----
m = Map()
m.area(0, 0, 640, 640, 'yard', 150)
m.add(1, 96, 320, 0)
items(LANTERN, [(560, 240), (560, 400)]); items(ANGEL, [(300, 300)]); items(TREE, [(60, 60), (60, 580)]); note(1, 590, 320)
items(MED, [(120, 560)]); items(ROUNDS, [(120, 80)]); items(SHELLS, [(340, 560)])
foes('k', [(380, 150), (380, 480)]); foes('p', [(460, 320)]); foes('s', [(250, 560)], NORMAL)
m.door_y(640, 320, 384, kind='secret', wall='PMBRICK')                       # sekret 1: skład świec
m.area(256, 720, 448, 912, 'room', 150, secret=True)
items(MED, [(300, 780), (400, 780)]); items(SHELLS, [(300, 870), (400, 870)]); items(DYNA, [(350, 830)]); items(FURY, [(350, 880)])
m.door_x(640, 288, 352, wall='PMBRICK')

# ---- przedsionek ----
m.area(720, 160, 1040, 480, 'chapel', 150, ceil=200)
items(CANDLES, [(740, 180), (1020, 180), (740, 460), (1020, 460)]); items(MED, [(780, 320), (1000, 320)]); items(SHELLS, [(880, 200)]); items(ROUNDS, [(880, 440)])
foes('k', [(860, 260), (860, 380)]); foes('s', [(930, 320)], HARD)
m.door_x(1040, 288, 352, wall='PMBRICK')

# ---- nawa główna ----
m.area(1120, 0, 2320, 640, 'chapel', 150, ceil=320)
for bx in (1260, 1440, 1620, 1800, 1980):
    m.block(bx, 100, bx+120, 150, 28, 'PMSEAT', on='chapel'); m.block(bx, 490, bx+120, 540, 28, 'PMSEAT', on='chapel')
m.block(2200, 270, 2280, 370, 40, 'PMSTONE', on='chapel')
items(CANDLES, [(1140, 20), (1140, 620), (2300, 20), (2300, 620)]); items(MED, [(1160, 320), (2220, 120), (2220, 520)]); items(OIL, [(1300, 320), (2050, 320)]); items(SHELLS, [(1500, 320), (1900, 320)]); items(ROUNDS, [(1350, 320), (2050, 320)]); items(DYNA, [(1700, 320)])
foes('k', [(1300, 250), (1300, 390), (1700, 220), (1700, 420), (2100, 220), (2100, 420)]); foes('s', [(1540, 320), (1900, 320)]); foes('l', [(1800, 320)]); foes('h', [(2000, 320)], NORMAL); foes('n', [(2150, 320)], HARD)
wave(1, (1700, 320, 360), [('k', 1160, 40), ('k', 1160, 600), ('s', 1500, 60), ('s', 1500, 580), ('s', 1900, 60), ('s', 1900, 580), ('l', 2280, 40), ('l', 2280, 600), ('h', 1700, 400, 0, NORMAL), ('n', 1700, 240, 0, HARD)], sight=False)

# ---- kaplica północna (klucz mosiężny) ----
m.door_y(-80, 1296, 1360, wall='PMBRICK')
m.area(1100, -480, 1560, -80, 'chapel', 150, ceil=200)
m.block(1280, -430, 1380, -380, 36, 'PMSTONE', on='chapel')
items(BRASSKEY, [(1330, -440)]); items(CANDLES, [(1120, -460), (1540, -460), (1120, -100), (1540, -100)]); items(MED, [(1200, -260), (1450, -260)]); items(SHELLS, [(1330, -120)]); items(ROUNDS, [(1330, -300)]); note(2, 1330, -150)
foes('s', [(1200, -380), (1450, -380)]); foes('l', [(1330, -260)]); foes('n', [(1200, -160), (1450, -160)], NORMAL)
wave(2, (1330, -280, 180), [('s', 1130, -450), ('s', 1530, -450), ('l', 1130, -120), ('l', 1530, -120), ('m', 1330, -200, 0, NORMAL), ('h', 1330, -380, 0, HARD)], sight=False)
m.door_x(1020, -330, -266, kind='secret', wall='PMBRICK')                     # sekret 2: pochowane dzwonki
m.area(820, -420, 1020, -200, 'room', 150, secret=True)
items(MED, [(870, -370), (970, -370)]); items(DYNAMITE, [(920, -310)]); items(DYNA, [(870, -240), (970, -240)]); items(SHELLS, [(920, -370)])

# ---- spowiednia (klucz kościany) ----
m.door_y(640, 1296, 1360, wall='PMBRICK')
m.area(1100, 720, 1560, 1120, 'chapel', 150, ceil=200)
for bx in (1160, 1400): m.block(bx, 780, bx+50, 900, 60, 'PMWOOD', on='chapel'); m.block(bx, 940, bx+50, 1060, 60, 'PMWOOD', on='chapel')
items(BONEKEY, [(1330, 1090)]); items(CANDLES, [(1120, 740), (1540, 740), (1120, 1100), (1540, 1100)]); items(MED, [(1250, 920), (1450, 760)]); items(SHELLS, [(1330, 760)]); items(ROUNDS, [(1330, 920)])
foes('m', [(1330, 1000)]); foes('s', [(1230, 760), (1430, 1080)]); foes('h', [(1330, 840)], NORMAL); foes('n', [(1250, 1060)], HARD)
wave(3, (1330, 920, 180), [('s', 1130, 750), ('s', 1530, 750), ('h', 1130, 1090), ('h', 1530, 1090), ('m', 1330, 790, 0, NORMAL), ('l', 1330, 1050, 0, HARD)], sight=False)

# ---- kaplica Świętych (północny wschód) ----
m.door_y(-80, 2000, 2064, wall='PMBRICK')
m.area(1800, -480, 2300, -80, 'chapel', 150, ceil=200)
m.block(2000, -330, 2100, -230, 40, 'PMSTONE', on='chapel')
items(ANGEL, [(2050, -200)]); items(CANDLES, [(1820, -460), (2280, -460), (1820, -100), (2280, -100)]); items(MED, [(1880, -260), (2220, -260)]); items(SHELLS, [(2150, -150)]); items(ROUNDS, [(2050, -430)])
foes('n', [(1900, -380), (2200, -380)]); foes('s', [(1950, -180), (2150, -180)]); foes('h', [(2050, -400)])
wave(4, (2050, -180, 180), [('n', 1830, -450), ('n', 2270, -450), ('s', 1830, -120), ('s', 2270, -120), ('h', 2050, -450, 0, NORMAL), ('l', 1900, -280, 0, HARD)], sight=False)

# ---- zakrystia ----
m.door_y(640, 2000, 2064, wall='PMBRICK')
m.area(1800, 720, 2300, 1120, 'chapel', 150, ceil=200)
m.block(1950, 860, 2150, 920, 34, 'PMWOOD', on='chapel')
items(CANDLES, [(1820, 740), (2280, 740), (1820, 1100), (2280, 1100)]); items(MED, [(1880, 1000), (2220, 1000)]); items(SHELLS, [(2050, 780), (2050, 1060)]); items(ROUNDS, [(1880, 780), (2220, 780)]); items(TOMMY, [(2050, 1000)], HARD)
foes('h', [(1900, 960), (2200, 960)]); foes('s', [(2050, 800)]); foes('m', [(2050, 1080)])
m.door_y(1120, 1980, 2044, kind='secret', wall='PMBRICK')                     # sekret 3: skarbiec kościoła
m.area(1900, 1200, 2200, 1400, 'room', 150, secret=True)
items(FURY, [(2050, 1300)]); items(MED, [(1950, 1250), (2150, 1250)]); items(DYNA, [(1950, 1350), (2150, 1350)]); items(SHELLS, [(2050, 1250)])

# ---- transept i wieża ----
m.door_x(2320, 288, 352, kind='lock', wall='PMBRICK', lock=3)
m.area(2400, 160, 2880, 480, 'chapel', 150, ceil=240)
m.block(2560, 256, 2720, 304, 34, 'PMSTONE', on='chapel')
items(CANDLES, [(2420, 180), (2860, 180), (2860, 460), (2420, 460)]); items(MED, [(2440, 320), (2850, 320)]); items(OIL, [(2640, 320)]); items(SHELLS, [(2640, 440)]); items(ROUNDS, [(2640, 200)])
foes('s', [(2520, 400), (2800, 250)]); foes('h', [(2640, 400)]); foes('n', [(2520, 220)], NORMAL); foes('l', [(2800, 400)], HARD)
wave(5, (2640, 340, 150), [('s', 2430, 190), ('s', 2860, 190), ('l', 2430, 460), ('l', 2860, 460), ('n', 2640, 190, 0, HARD)], sight=False)
m.door_y(480, 2608, 2672, kind='lock', wall='PMBRICK', lock=2)
m.area(2400, 560, 3040, 1040, 'chapel', 170, ceil=320)
for bx, by in ((2460, 640), (2460, 940), (2940, 640), (2940, 940)): m.block(bx, by, bx+64, by+60, 40, 'PMSTONE', on='chapel')
for px, py in ((2580, 800), (2830, 800)): m.block(px, py, px+48, py+48, 320, 'PMBRICK', on='chapel')
items(MED, [(2430, 590), (2430, 1010), (3010, 590), (3010, 1010)]); items(SHELLS, [(2720, 600), (2720, 1010)]); items(ROUNDS, [(2440, 830), (3010, 830)]); items(CANDLES, [(2430, 700), (3010, 700), (2430, 940), (3010, 940)])
wave(6, (2720, 680, 130), [('b', 2900, 800), ('s', 2860, 620), ('s', 2860, 990), ('s', 2540, 620), ('s', 2540, 990), ('h', 2720, 720, 0, NORMAL), ('l', 2980, 700, 0, HARD), ('l', 2980, 910, 0, HARD)], sight=False)
m.door_x(3040, 768, 832, kind='bars', tag=30, wall='PMBRICK')
m.area(3120, 704, 3360, 896, 'chapel', 150, ceil=200, wall='PMBRICK')
items(CANDLES, [(3150, 730), (3150, 870)]); items(MED, [(3300, 800)])
m.exit_x = 3360

ok = m.check_reach('MAP10', ())
for kid in (BRASSKEY, BONEKEY):
    kp = [(t[0], t[1]) for t in m.things if t[2] == kid][0]
    assert ok(*kp), 'klucz nieosiagalny'
ok = m.check_reach('MAP10', (2, 3, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP10', (3,))(2720, 700), 'wieza dostepna bez klucza koscianego'
assert not m.check_reach('MAP10', ())(2640, 340), 'transept bez klucza'
m.write('MAP10')
