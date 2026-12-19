# ----- MAP09: Katakumby (wykonywane z maps.py) -----
F = -96
m = Map()
m.area(0, 0, 512, 512, 'chapel', 150, wall='PMCRYPT')
m.add(1, 96, 256, 0)
items(CANDLES, [(30, 30), (30, 480), (480, 30), (480, 480)]); items(MED, [(120, 450)]); items(ROUNDS, [(120, 60)]); items(SHELLS, [(400, 450)]); note(1, 440, 256)
foes('n', [(300, 150), (300, 360)], HARD)
m.stairs_x(512, 192, 320, 0, F, 144, kind='chapel', wall='PMCRYPT')

# ---- hub: sala schodów ----
m.area(704, 64, 1280, 448, 'crypt', 150, ceil=64)
for bx, by in ((800, 130), (800, 340), (1120, 130), (1120, 340)): m.block(bx, by, bx+48, by+48, 32, 'PMCRYPT', on='crypt')
items(CANDLES, [(724, 84), (724, 428), (1260, 84), (1260, 428)]); items(MED, [(780, 256), (1220, 256)]); items(SHELLS, [(990, 90)]); items(ROUNDS, [(990, 420)]); items(KADZ, [(990, 256)]); items(OIL, [(900, 256), (1080, 256)])
foes('n', [(900, 256), (1060, 256)]); foes('k', [(1000, 130)]); foes('s', [(1000, 380)], NORMAL)
wave(1, (990, 256, 220), [('n', 740, 90), ('n', 740, 420), ('n', 1250, 90), ('n', 1250, 420), ('s', 990, 100, 0, NORMAL), ('l', 990, 400, 0, HARD)], sight=False)

# ---- biblioteka umarłych (północ) ----
m.door_y(-16, 960, 1024, floor=F, wall='PMCRYPT')
m.area(800, -400, 1200, -16, 'crypt', 150, ceil=64)
for bx in (850, 1090): m.block(bx, -350, bx+60, -300, 36, 'PMWOOD', on='crypt'); m.block(bx, -150, bx+60, -100, 36, 'PMWOOD', on='crypt')
items(CANDLES, [(820, -380), (1180, -380), (820, -36), (1180, -36)]); items(MED, [(900, -230), (1100, -230)]); items(SHELLS, [(1000, -360)]); items(ROUNDS, [(1000, -70)]); note(2, 1000, -230)
foes('n', [(900, -250), (1100, -250)]); foes('w', [(1000, -200)]); foes('s', [(1000, -330)], HARD)
wave(2, (1000, -220, 200), [('n', 830, -380), ('n', 1170, -380), ('w', 830, -50), ('w', 1170, -50), ('l', 1000, -360, 0, NORMAL)], sight=False)
m.door_x(720, -250, -186, kind='secret', floor=F, wall='PMCRYPT')            # sekret 1: skarbiec kopistów
m.area(520, -330, 720, -120, 'crypt', 150, secret=True)
items(FURY, [(620, -230)]); items(MED, [(560, -290), (680, -290)]); items(DYNA, [(560, -160), (680, -160)]); items(SHELLS, [(620, -290)])

# ---- komora kości (klucz) ----
m.door_y(448, 960, 1024, floor=F, wall='PMCRYPT')
m.area(800, 528, 1200, 928, 'crypt', 150, ceil=64)
for bx, by in ((850, 580), (1090, 580), (850, 820), (1090, 820)): m.block(bx, by, bx+60, by+60, 40, 'PMCRYPT', on='crypt')
items(BRASSKEY, [(1000, 900)]); items(CANDLES, [(820, 548), (1180, 548), (820, 908), (1180, 908)]); items(MED, [(900, 730), (1100, 730)]); items(SHELLS, [(1000, 560)]); items(ROUNDS, [(1000, 740)])
foes('n', [(900, 700), (1100, 700)]); foes('m', [(1000, 840)]); foes('h', [(1000, 640)], HARD)
wave(3, (1000, 740, 180), [('n', 830, 560), ('n', 1170, 560), ('s', 830, 910), ('s', 1170, 910), ('m', 1000, 600, 0, NORMAL), ('l', 1000, 880, 0, HARD)], sight=False)
m.door_x(720, 700, 764, kind='secret', floor=F, wall='PMCRYPT')               # sekret 2: kryjówka kościelnego
m.area(520, 620, 720, 820, 'crypt', 150, secret=True)
items(MED, [(570, 660), (670, 660)]); items(DYNAMITE, [(620, 720)]); items(DYNA, [(570, 780), (670, 780)]); items(SHELLS, [(620, 660)])

# ---- ossuarium ----
m.door_x(1280, 224, 288, floor=F, wall='PMCRYPT')
m.area(1360, 64, 2000, 448, 'crypt', 150, ceil=64)
for bx in (1450, 1600, 1750, 1880):
    m.block(bx, 120, bx+40, 160, 40, 'PMCRYPT', on='crypt'); m.block(bx, 350, bx+40, 390, 40, 'PMCRYPT', on='crypt')
items(CANDLES, [(1380, 84), (1380, 428), (1980, 84), (1980, 428)]); items(MED, [(1400, 256), (1940, 256)]); items(SHELLS, [(1680, 90), (1680, 420)]); items(ROUNDS, [(1530, 256), (1820, 256)])
foes('n', [(1500, 200), (1500, 320), (1700, 256), (1900, 200), (1900, 320)]); foes('s', [(1620, 256)]); foes('l', [(1780, 256)], NORMAL); foes('h', [(1700, 130)], HARD)
wave(4, (1680, 256, 280), [('n', 1380, 90), ('n', 1380, 420), ('n', 1980, 90), ('n', 1980, 420), ('s', 1680, 80), ('s', 1680, 430), ('h', 1680, 256, 0, NORMAL), ('w', 1520, 256, 0, HARD)], sight=False)
m.door_y(-16, 1660, 1724, kind='secret', floor=F, wall='PMCRYPT')            # sekret 3: krypta zakonników
m.area(1560, -300, 1800, -16, 'crypt', 150, secret=True)
items(FURY, [(1680, -200)]); items(MED, [(1610, -250), (1750, -250)]); items(DYNA, [(1610, -60), (1750, -60)]); items(SHELLS, [(1680, -250)])

# ---- nawa katakumb ----
m.door_x(2000, 224, 288, kind='lock', floor=F, wall='PMCRYPT', lock=3)
m.area(2080, 0, 2560, 512, 'crypt', 150, ceil=96)
for bx in (2150, 2300, 2450): m.block(bx, 120, bx+40, 160, 50, 'PMCRYPT', on='crypt'); m.block(bx, 350, bx+40, 390, 50, 'PMCRYPT', on='crypt')
m.block(2260, 230, 2380, 280, 30, 'PMSTONE', on='crypt')
items(CANDLES, [(2100, 20), (2100, 490), (2540, 20), (2540, 490)]); items(MED, [(2120, 256), (2520, 256)]); items(SHELLS, [(2320, 60), (2320, 450)]); items(ROUNDS, [(2200, 256), (2440, 256)]); note(3, 2110, 100)
foes('n', [(2200, 200), (2420, 200), (2320, 400)]); foes('h', [(2320, 320)]); foes('l', [(2200, 420)]); foes('s', [(2450, 440)], NORMAL)
wave(5, (2320, 320, 250), [('n', 2100, 40), ('n', 2540, 40), ('n', 2100, 480), ('n', 2540, 480), ('s', 2320, 60), ('s', 2320, 460), ('h', 2120, 256, 0, HARD), ('l', 2520, 256, 0, HARD)], sight=False)

# ---- komora Kolosa ----
m.door_y(512, 2288, 2352, floor=F, wall='PMCRYPT')
m.area(2000, 592, 2640, 1072, 'crypt', 170, ceil=160)
for bx, by in ((2060, 650), (2060, 960), (2540, 650), (2540, 960)): m.block(bx, by, bx+56, by+56, 50, 'PMCRYPT', on='crypt')
for px, py in ((2220, 780), (2420, 780)): m.block(px, py, px+48, py+48, 160, 'PMCRYPT', on='crypt')
items(MED, [(2030, 620), (2030, 1040), (2610, 620), (2610, 1040)]); items(SHELLS, [(2320, 620), (2320, 1040)]); items(ROUNDS, [(2030, 830), (2610, 830)]); items(CANDLES, [(2020, 700), (2620, 700), (2020, 960), (2620, 960)])
wave(6, (2320, 680, 140), [('o', 2420, 920), ('n', 2200, 640), ('n', 2440, 640), ('n', 2200, 1040), ('n', 2440, 1040), ('s', 2320, 840, 0, NORMAL), ('h', 2100, 830, 0, HARD), ('h', 2560, 830, 0, HARD)], sight=False)
m.door_x(2640, 800, 864, kind='bars', tag=30, floor=F, wall='PMCRYPT')
m.area(2720, 736, 2960, 928, 'crypt', 150, wall='PMCRYPT')
items(CANDLES, [(2750, 760), (2750, 900)]); items(MED, [(2900, 832)])
m.exit_x = 2960

ok = m.check_reach('MAP09', ())
kp = [(t[0], t[1]) for t in m.things if t[2] == BRASSKEY][0]
assert ok(*kp), 'klucz nieosiagalny'
ok = m.check_reach('MAP09', (3, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP09', ())(2320, 256), 'nawa dostepna bez klucza'
m.write('MAP09')
