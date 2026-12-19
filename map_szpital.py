# ----- MAP08: Szpital Świętego Łazarza (wykonywane z maps.py) -----
m = Map()
m.area(0, 0, 640, 640, 'ward', 150)
m.add(1, 96, 320, 0)
items(CANDLES, [(30, 30), (30, 610)]); items(MED, [(120, 560)]); items(ROUNDS, [(120, 80)]); items(SHELLS, [(560, 560)]); note(1, 580, 320)
m.block(260, 100, 400, 150, 30, 'PMWOOD', on='ward'); m.block(260, 490, 400, 540, 30, 'PMWOOD', on='ward')
foes('k', [(300, 300)]); foes('p', [(420, 180), (420, 460)]); foes('l', [(500, 320)], NORMAL)
m.door_y(640, 320, 384, kind='secret', wall='PMTILE')                         # sekret 1: schowek pielęgniarek
m.area(256, 720, 448, 912, 'room', 150, secret=True)
items(MED, [(300, 780), (400, 780)]); items(SHELLS, [(300, 870), (400, 870)]); items(DYNA, [(350, 830)]); items(FURY, [(350, 880)])
m.door_x(640, 288, 352, wall='PMTILE')

# ---- korytarz główny ----
m.area(720, 240, 1840, 400, 'ward', 140)
items(CANDLES, [(740, 260), (1820, 380)]); items(MED, [(780, 320), (1780, 320)]); items(ROUNDS, [(1300, 320)]); items(KOLK, [(1300, 280)]); items(SHELLS, [(1000, 320), (1540, 320)])
foes('s', [(1000, 300), (1500, 340)]); foes('h', [(1250, 320)]); foes('k', [(900, 330), (1650, 280)]); foes('p', [(1150, 270)])
wave(1, (1280, 320, 240), [('s', 760, 260), ('s', 1820, 380), ('p', 1100, 380), ('p', 1460, 260), ('l', 1280, 260, 0, NORMAL), ('h', 1280, 380, 0, HARD)], sight=False)
# sale chorych na południe
m.door_y(400, 912, 976, wall='PMTILE')
m.area(760, 480, 1080, 800, 'ward', 150)
for bx, by in ((790, 510), (790, 640), (950, 510), (950, 640)): m.block(bx, by, bx+60, by+40, 26, 'PMWOOD', on='ward')
items(CANDLES, [(780, 490), (1060, 780)]); items(MED, [(1020, 560)]); items(SHELLS, [(900, 770)]); note(2, 940, 500)
foes('m', [(900, 600), (1020, 700)]); foes('k', [(850, 720)]); foes('l', [(1040, 510)], NORMAL)
wave(2, (920, 640, 150), [('s', 790, 780), ('s', 1060, 500), ('k', 1060, 780), ('m', 900, 560, 0, HARD)], sight=False)
m.door_y(400, 1296, 1360, wall='PMTILE')
m.area(1160, 480, 1480, 800, 'ward', 150)
for bx, by in ((1190, 510), (1190, 640), (1350, 510), (1350, 640)): m.block(bx, by, bx+60, by+40, 26, 'PMWOOD', on='ward')
items(BONEKEY, [(1320, 780)]); items(CANDLES, [(1180, 490), (1460, 780)]); items(MED, [(1300, 500), (1440, 650)]); items(SHELLS, [(1250, 780)]); items(ROUNDS, [(1170, 700)])
foes('h', [(1260, 700)]); foes('l', [(1400, 560)]); foes('s', [(1200, 780)], NORMAL); foes('m', [(1440, 770)], HARD)
wave(3, (1320, 680, 160), [('h', 1280, 500), ('s', 1460, 500), ('s', 1200, 780), ('l', 1440, 780), ('h', 1320, 520, 0, NORMAL)], sight=False)
m.door_y(400, 1664, 1728, wall='PMTILE')
m.area(1560, 480, 1840, 800, 'ward', 150)
items(CANDLES, [(1580, 500), (1820, 780)]); items(MED, [(1650, 520)]); items(SHELLS, [(1750, 560)]); items(DYNA, [(1700, 780)]); items(TOMMY, [(1700, 640)], HARD)
foes('l', [(1620, 600), (1780, 700)]); foes('h', [(1700, 700)]); foes('k', [(1600, 760)])
m.door_y(160, 1680, 1744, kind='secret', wall='PMTILE')                       # sekret 2: kostnica przy windzie
m.area(1640, -160, 1832, 160, 'room', 150, secret=True)
items(MED, [(1690, -100), (1790, -100)]); items(DYNAMITE, [(1740, 20)]); items(DYNA, [(1690, 60), (1790, 60)]); items(SHELLS, [(1740, -100)])
# sala operacyjna na północ
m.door_y(160, 1264, 1328, wall='PMTILE')
m.area(1000, -240, 1560, 160, 'ward', 160, ceil=160)
m.block(1210, -90, 1350, 10, 34, 'PMWOOD', on='ward'); m.block(1080, -210, 1140, -170, 40, 'PMCRATE', on='ward'); m.block(1470, 90, 1530, 130, 40, 'PMCRATE', on='ward')
items(CANDLES, [(1020, -220), (1540, -220), (1020, 140), (1540, 140)]); items(MED, [(1120, 80), (1440, -150)]); items(SHELLS, [(1280, 120)]); items(ROUNDS, [(1280, -180)]); note(3, 1290, -200)
foes('h', [(1130, -120), (1450, -120)]); foes('s', [(1280, -200)]); foes('l', [(1400, 80)], NORMAL)
wave(4, (1280, -140, 200), [('h', 1070, -110), ('h', 1500, -200), ('s', 1070, 100), ('s', 1520, 40), ('l', 1280, -200, 0, NORMAL), ('h', 1280, 130, 0, HARD)], sight=False)

# ---- atrium i ordynatornia ----
m.door_x(1840, 288, 352, wall='PMTILE')
m.area(1920, 0, 2400, 640, 'ward', 140)
m.block(2100, 250, 2220, 390, 36, 'PMSTONE', on='ward')
for by in (60, 540): m.block(2000, by, 2060, by+40, 26, 'PMWOOD', on='ward'); m.block(2300, by, 2360, by+40, 26, 'PMWOOD', on='ward')
items(CANDLES, [(1940, 20), (1940, 620), (2380, 20), (2380, 620)]); items(MED, [(1960, 320), (2360, 320), (2160, 560)]); items(SHELLS, [(2160, 90), (2160, 620)]); items(ROUNDS, [(2000, 330), (2330, 330)])
foes('h', [(2050, 160), (2050, 480)]); foes('s', [(2320, 160), (2320, 480)]); foes('l', [(2160, 220)]); foes('m', [(2380, 320)], NORMAL)
wave(5, (2160, 460, 260), [('s', 1950, 30), ('s', 1950, 610), ('h', 2380, 30), ('h', 2380, 610), ('l', 2160, 40), ('l', 2160, 600), ('k', 2160, 450, 0, NORMAL), ('p', 2160, 200, 0, NORMAL)], sight=False)
m.door_y(0-80, 2096, 2160, kind='secret', wall='PMTILE')                      # sekret 3: laboratorium
m.area(2000, -320, 2300, -80, 'room', 150, secret=True)
items(FURY, [(2150, -240)]); items(MED, [(2040, -150), (2260, -150)]); items(DYNA, [(2040, -280), (2260, -280)]); items(SHELLS, [(2150, -150)])
m.door_x(2400, 288, 352, kind='lock', wall='PMTILE', lock=2)
m.area(2480, 160, 2960, 480, 'ward', 150, ceil=150)
m.block(2640, 256, 2768, 320, 32, 'PMWOOD', on='ward')
items(CANDLES, [(2500, 180), (2940, 180), (2940, 460)]); items(MED, [(2520, 320), (2930, 320)]); items(SHELLS, [(2700, 440)]); items(ROUNDS, [(2700, 200)])
foes('h', [(2600, 400), (2880, 250)]); foes('s', [(2800, 400)]); foes('l', [(2560, 300)], NORMAL)
wave(6, (2720, 340, 150), [('h', 2500, 200), ('h', 2940, 200), ('s', 2500, 450), ('s', 2940, 450), ('m', 2720, 180, 0, HARD)], sight=False)

# ---- sala zabiegowa: Doktor Łazarz ----
m.door_y(480, 2704, 2768, wall='PMTILE')
m.area(2448, 560, 3120, 1040, 'ward', 150, ceil=176)
for bx, by in ((2500, 640), (2500, 940), (2940, 640), (2940, 940)): m.block(bx, by, bx+64, by+60, 40, 'PMCRATE', on='ward')
for px, py in ((2640, 800), (2860, 800)): m.block(px, py, px+48, py+48, 176, 'PMTILE', on='ward')
items(MED, [(2470, 590), (2470, 1010), (3090, 590), (3090, 1010)]); items(SHELLS, [(2740, 600), (2740, 1010)]); items(ROUNDS, [(2480, 800), (3080, 800)]); items(CANDLES, [(2470, 700), (3090, 700), (2470, 940), (3090, 940)])
wave(7, (2736, 640, 130), [('j', 2960, 800), ('h', 2900, 620), ('h', 2900, 990), ('s', 2580, 620), ('s', 2580, 990), ('l', 2800, 700), ('l', 2800, 910, 0, NORMAL), ('k', 3000, 700, 0, HARD), ('k', 3000, 910, 0, HARD)], sight=False)
m.door_x(3120, 768, 832, kind='bars', tag=30, wall='PMTILE')
m.area(3200, 704, 3440, 896, 'ward', 150, wall='PMTILE')
items(CANDLES, [(3230, 730), (3230, 870)]); items(MED, [(3380, 800)])
m.exit_x = 3440

ok = m.check_reach('MAP08', ())
kp = [(t[0], t[1]) for t in m.things if t[2] == BONEKEY][0]
assert ok(*kp), 'klucz nieosiagalny'
ok = m.check_reach('MAP08', (2, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP08', ())(2720, 340), 'ordynatornia dostepna bez klucza'
m.write('MAP08')
