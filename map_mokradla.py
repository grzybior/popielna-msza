# ----- MAP06: Mokradła (wykonywane z maps.py) -----
m = Map()
# ---- brzeg ----
m.area(0, 0, 768, 640, 'yard', 150)
m.add(1, 96, 320, 0)
items(TREE, [(80, 80), (80, 560), (700, 80), (700, 560), (400, 40), (400, 600)]); items(LANTERN, [(640, 240), (640, 400)])
items(CROSS, [(260, 300), (500, 520)]); note(1, 700, 320)
foes('t', [(500, 160), (500, 480)]); foes('k', [(360, 320), (600, 100)]); foes('t', [(300, 560)], NORMAL); foes('d', [(640, 580)], HARD)
items(MED, [(150, 560)]); items(ROUNDS, [(150, 80)]); items(SHELLS, [(660, 40)])
wave(1, (500, 320, 200), [('t', 640, 140), ('t', 640, 500), ('k', 150, 150), ('k', 150, 490), ('d', 480, 320, 100, HARD)], sight=False)
m.door_y(640, 320, 384, kind='secret', wall='PMBRICK')                    # sekret 1: zatopiona piwnica
m.area(256, 720, 448, 912, 'room', 140, secret=True)
items(MED, [(300, 780), (400, 780)]); items(SHELLS, [(300, 870), (400, 870)]); items(DYNA, [(350, 830)])
m.door_x(768, 288, 352, wall='PMWOOD')

# ---- pomost nad bagnem ----
m.area(848, 160, 1600, 480, 'yard', 150)
for ix, iy in ((960, 190), (960, 400), (1200, 190), (1200, 400), (1440, 190), (1440, 400)):
    m.block(ix, iy, ix+96, iy+48, 24, 'PMSTONE', on='yard', light=150)
items(TREE, [(880, 180), (1570, 460)]); items(LANTERN, [(1100, 300), (1340, 300)])
foes('t', [(1050, 300), (1300, 260)]); foes('k', [(1500, 300)]); foes('t', [(1150, 440)], NORMAL)
items(MED, [(900, 300)]); items(ROUNDS, [(1560, 200)]); items(SHELLS, [(1560, 440)]); items(ROUNDS, [(1530, 200)]); items(SHELLS, [(1530, 440)]); items(MED, [(1530, 320)])
wave(2, (1200, 320, 220), [('t', 900, 180), ('t', 900, 460), ('t', 1560, 180), ('t', 1560, 460), ('k', 1200, 170), ('d', 1200, 460, 0, HARD)], sight=False)

# ---- chata flisaka (klucz) ----
m.door_y(480, 1104, 1168, wall='PMWOOD')
m.area(880, 560, 1488, 960, 'room', 140, ceil=128)
for bx, by in ((928, 620), (1344, 620), (928, 860), (1344, 860)):
    m.block(bx, by, bx+112, by+48, 32, 'PMWOOD', on='room')
items(BRASSKEY, [(1184, 930)]); note(2, 1180, 600)
items(CANDLES, [(900, 580), (1470, 580), (900, 940), (1470, 940)]); items(MED, [(1000, 760), (1370, 760)]); items(SHELLS, [(1180, 760)]); items(ROUNDS, [(1100, 940)])
foes('t', [(1000, 700), (1360, 700), (1180, 880)]); foes('k', [(1100, 800), (1280, 800)]); foes('w', [(1180, 700)], HARD)
wave(3, (1184, 760, 170), [('t', 900, 580), ('t', 1470, 580), ('t', 900, 940), ('k', 1470, 940), ('t', 1180, 940, 0, NORMAL), ('w', 1180, 640, 0, HARD)], sight=False)
m.door_x(1488, 736, 800, kind='secret', wall='PMWOOD')                    # sekret 2: kryjówka przemytnika
m.area(1568, 688, 1808, 880, 'room', 150, secret=True)
items(FURY, [(1770, 780)]); items(MED, [(1610, 720), (1610, 850)]); items(DYNA, [(1700, 720), (1700, 850)]); items(SHELLS, [(1770, 720), (1770, 850)])

# ---- trzcinowisko ----
m.door_x(1600, 288, 352, wall='PMWOOD')
m.area(1680, 0, 2400, 640, 'yard', 150)
for bx, by in ((1760, 100), (1760, 480), (1960, 280), (2180, 100), (2180, 480), (2100, 300)):
    m.block(bx, by, bx+80, by+56, 28, 'PMSTONE', on='yard', light=150)
items(TREE, [(1710, 30), (1710, 610), (2370, 30), (2370, 610)]); items(LANTERN, [(1900, 60), (1900, 580), (2300, 320)])
items(MED, [(1720, 320), (2350, 100), (2350, 540)]); items(SHELLS, [(2000, 60), (2000, 590)]); items(ROUNDS, [(2250, 200), (2250, 440)]); items(ROUNDS, [(2220, 200), (2220, 440)]); items(SHELLS, [(2000, 100)]); items(DYNA, [(1880, 330)])
foes('t', [(1900, 200), (1900, 440), (2080, 200), (2080, 440), (2300, 320)]); foes('k', [(2000, 400)]); foes('t', [(2250, 80), (2250, 560)], NORMAL); foes('d', [(2200, 320), (1800, 320)], HARD)
wave(4, (2040, 320, 240), [('t', 1790, 45), ('t', 1790, 595), ('t', 2320, 45), ('t', 2320, 595), ('k', 1700, 320), ('k', 2330, 320), ('d', 2040, 40, 0, HARD), ('d', 2040, 600, 0, HARD),
                          ('w', 2050, 430, 0, NORMAL)], sight=False)

# ---- semafor (mosiężny klucz) ----
m.door_x(2400, 288, 352, kind='lock', wall='PMWOOD', lock=3)
m.area(2480, 160, 2960, 480, 'room', 140, ceil=144)
m.block(2640, 256, 2768, 320, 32, 'PMWOOD', on='room'); m.block(2540, 200, 2604, 250, 36, 'PMCRATE', on='room'); m.block(2860, 390, 2924, 440, 36, 'PMCRATE', on='room')
items(CANDLES, [(2500, 180), (2940, 180), (2940, 460)]); items(MED, [(2520, 320), (2930, 320)]); items(SHELLS, [(2700, 440)]); items(ROUNDS, [(2700, 200)]); note(3, 2560, 450)
foes('t', [(2600, 400), (2880, 250)]); foes('k', [(2800, 400), (2560, 300)]); foes('w', [(2720, 360)], NORMAL)
wave(5, (2720, 340, 150), [('w', 2560, 200), ('w', 2900, 200), ('t', 2500, 440), ('t', 2940, 300), ('k', 2720, 180, 0, HARD)], sight=False)
m.door_y(80, 2704, 2768, kind='secret', wall='PMBRICK')                   # sekret 3: lampa zwrotniczego
m.area(2640, -160, 2832, 80, 'room', 150, secret=True)
items(FURY, [(2736, -100)]); items(MED, [(2690, 0), (2780, 0)]); items(DYNAMITE, [(2736, -20)]); items(DYNA, [(2690, -100), (2780, -100)])

# ---- zajezdnia: Zawiadowca ----
m.door_y(480, 2704, 2768, wall='PMWOOD')
m.area(2448, 560, 3120, 1040, 'room', 130, ceil=176)
for bx, by in ((2500, 640), (2500, 940), (2940, 640), (2940, 940)):
    m.block(bx, by, bx+64, by+60, 40, 'PMCRATE', on='room')
for px, py in ((2640, 800), (2860, 800)):
    m.block(px, py, px+48, py+48, 176, 'PMBRICK', on='room')
items(MED, [(2470, 590), (2470, 1010), (3090, 590), (3090, 1010)]); items(SHELLS, [(2740, 600), (2740, 1010)]); items(ROUNDS, [(2480, 800), (3080, 800)]); items(CANDLES, [(2470, 700), (3090, 700), (2470, 940), (3090, 940)])
wave(6, (2736, 640, 130), [('z', 2960, 800), ('t', 2900, 620), ('t', 2900, 990), ('t', 2580, 620), ('t', 2580, 990), ('k', 2800, 700), ('k', 2800, 910, 0, NORMAL),
                          ('d', 3000, 700, 0, HARD), ('d', 3000, 910, 0, HARD)], sight=False)
m.door_x(3120, 768, 832, kind='bars', tag=30, wall='PMBRICK')
m.area(3200, 704, 3440, 896, 'room', 150, wall='PMBRICK')
items(CANDLES, [(3230, 730), (3230, 870)]); items(MED, [(3380, 800)])
m.exit_x = 3440

ok = m.check_reach('MAP06', ())
kp = [(t[0], t[1]) for t in m.things if t[2] == BRASSKEY][0]
assert ok(*kp), 'klucz nieosiagalny'
ok = m.check_reach('MAP06', (3, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP06', ())(2720, 340), 'semafor dostepny bez klucza'
print('wrogowie MAP06:', [sum(1 for t in m.things if sk in t[4] and (t[2] in set(FIXED.values()) or t[2] == SPOT)) for sk in (2, 3, 4)])
m.write('MAP06')
