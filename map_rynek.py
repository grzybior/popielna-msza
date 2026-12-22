# ----- MAP07: Rynek Popiołów (wykonywane z maps.py) -----
m = Map()
m.area(0, 0, 640, 640, 'yard', 150)
m.add(1, 96, 320, 0)
items(LANTERN, [(560, 240), (560, 400)]); items(CROSS, [(300, 100)]); items(TREE, [(60, 60), (60, 580)]); note(1, 580, 320)
items(MED, [(120, 560)]); items(ROUNDS, [(120, 80)]); items(SHELLS, [(340, 560)])
foes('k', [(300, 300), (420, 120)]); foes('p', [(420, 520)]); foes('l', [(480, 320)], NORMAL)
m.door_y(640, 320, 384, kind='secret', wall='PMBRICK')                       # sekret 1: skład pod bramą
m.area(256, 720, 448, 912, 'room', 150, secret=True)
items(MED, [(300, 780), (400, 780)]); items(SHELLS, [(300, 870), (400, 870)]); items(DYNA, [(350, 830)]); items(FURY, [(350, 880)])
m.door_x(640, 288, 352, wall='PMBRICK')

# ---- ulica główna ----
m.area(720, 160, 1840, 480, 'yard', 150)
for bx in (800, 1040, 1360, 1560):      # kramy nie zastawiają drzwi sekretu (x 1264..1328)
    m.block(bx, 190, bx+96, 238, 30, 'PMWOOD', on='yard', light=150); m.block(bx, 410, bx+96, 458, 30, 'PMWOOD', on='yard', light=150)
items(LANTERN, [(900, 320), (1180, 320), (1460, 320), (1720, 320)]); items(CANDLES, [(740, 180), (1820, 460)])
items(MED, [(760, 320), (1700, 200)]); items(ROUNDS, [(1000, 330), (1600, 330)]); items(SHELLS, [(1340, 330)])
foes('k', [(900, 270), (1180, 380), (1420, 260)]); foes('p', [(1100, 300), (1650, 400)]); foes('l', [(1560, 330)]); foes('s', [(1300, 330)], HARD)
wave(1, (1200, 320, 260), [('k', 780, 200), ('k', 780, 440), ('p', 1820, 200), ('p', 1820, 440), ('s', 1250, 190, 0, NORMAL), ('l', 1500, 320, 0, HARD), ('w', 1180, 440)], sight=False)
m.door_y(80, 1264, 1328, kind='secret', wall='PMBRICK')                      # sekret 2: poddasze
m.area(1200, -160, 1392, 80, 'room', 150, secret=True)
items(MED, [(1240, -100), (1350, -100)]); items(DYNAMITE, [(1296, -40)]); items(DYNA, [(1240, 0), (1350, 0)]); items(SHELLS, [(1296, -110)])

# ---- apteka (klucz) ----
m.door_y(480, 1104, 1168, wall='PMWOOD')
m.area(880, 560, 1488, 960, 'room', 150, ceil=128)
for bx, by in ((928, 620), (1344, 620), (928, 860), (1344, 860)): m.block(bx, by, bx+112, by+48, 32, 'PMWOOD', on='room')
m.block(1136, 660, 1232, 710, 36, 'PMCRATE', on='room')
items(CANDLES, [(900, 580), (1470, 580), (900, 940), (1470, 940)]); items(MED, [(1000, 760), (1370, 760)]); items(SHELLS, [(1180, 940)]); items(ROUNDS, [(1100, 900)])
note(2, 1180, 600)
foes('k', [(1000, 700), (1360, 700)]); foes('m', [(1100, 790)]); foes('l', [(1180, 880)], NORMAL); foes('h', [(1300, 900)], HARD)
wave(2, (1184, 760, 170), [('l', 900, 580), ('s', 1470, 580), ('s', 900, 940), ('k', 1470, 940), ('m', 1180, 860, 0, NORMAL)], sight=False)

# ---- rynek ----
m.door_x(1840, 288, 352, wall='PMBRICK')
m.area(1920, -160, 2800, 800, 'yard', 150)
m.block(2320, 300, 2400, 380, 34, 'PMSTONE', on='yard', light=150)              # fontanna
for bx, by in ((2000, 40), (2000, 600), (2200, 120), (2200, 560), (2520, 120), (2520, 560), (2680, 300)): m.block(bx, by, bx+80, by+48, 30, 'PMCRATE', on='yard', light=150)
items(ANGEL, [(2360, 250)]); items(LANTERN, [(1980, 330), (2700, 120), (2700, 560), (2360, 460), (2360, 60)]); items(TREE, [(1940, -130), (1940, 770), (2780, -130), (2780, 770)])
items(MED, [(1960, 320), (2740, 40), (2740, 700)]); items(SHELLS, [(2100, 330), (2600, 330)]); items(ROUNDS, [(2260, 700), (2480, 40)]); items(DYNA, [(2500, 330)])
note(3, 1960, 400)
foes('k', [(2100, 200), (2100, 460), (2440, 200), (2440, 460), (2600, 330)]); foes('l', [(2300, 120), (2300, 560)]); foes('s', [(2560, 330)]); foes('m', [(2090, 90), (2610, 650)])
wave(3, (2360, 450, 300), [('k', 1960, -100), ('k', 1960, 740), ('s', 2760, -100), ('s', 2760, 740), ('l', 2360, -100), ('l', 2360, 740), ('p', 2100, 330), ('p', 2600, 330),
                          ('h', 2360, 200, 0, HARD), ('w', 2200, 330, 0, NORMAL)], sight=False)

# ---- karczma (klucz mosiężny, pułapka z mimikiem) ----
m.door_y(-240, 2288, 2352, wall='PMWOOD')
m.area(2080, -640, 2640, -240, 'room', 150, ceil=128)
for bx, by in ((2128, -600), (2128, -380), (2520, -600), (2520, -380)): m.block(bx, by, bx+90, by+46, 30, 'PMWOOD', on='room')
m.block(2240, -560, 2480, -520, 34, 'PMWOOD', on='room')
items(BRASSKEY, [(2360, -600)]); items(CANDLES, [(2100, -620), (2620, -620), (2100, -260), (2620, -260)]); items(MED, [(2300, -300), (2430, -300)]); items(SHELLS, [(2200, -460)]); items(ROUNDS, [(2520, -460)])
foes('m', [(2200, -440), (2480, -440)]); foes('k', [(2360, -400)]); foes('s', [(2200, -300)], HARD)
wave(4, (2360, -420, 170), [('s', 2110, -610), ('s', 2610, -610), ('l', 2110, -270), ('k', 2610, -270), ('l', 2360, -330, 0, NORMAL)], sight=False)

# ---- kamienica (chirurg, sekret) ----
m.door_y(800, 2288, 2352, wall='PMWOOD')
m.area(2080, 880, 2640, 1280, 'room', 150, ceil=140)
for bx, by in ((2128, 940), (2512, 940), (2128, 1180), (2512, 1180)): m.block(bx, by, bx+90, by+46, 30, 'PMWOOD', on='room')
items(CANDLES, [(2100, 900), (2620, 900), (2100, 1260), (2620, 1260)]); items(MED, [(2270, 1220), (2520, 1020)]); items(SHELLS, [(2360, 960)]); items(ROUNDS, [(2360, 1240)]); items(TOMMY, [(2360, 1100)], HARD)
foes('h', [(2240, 1100), (2480, 1100)]); foes('l', [(2360, 1000)]); foes('k', [(2160, 1010)])
wave(5, (2360, 1090, 170), [('h', 2110, 910), ('s', 2610, 910), ('s', 2110, 1250), ('l', 2610, 1250), ('h', 2360, 920, 0, NORMAL)], sight=False)
m.door_x(2640, 1056, 1120, kind='secret', wall='PMBRICK')                     # sekret 3: skrytka złodzieja
m.area(2720, 1040, 2900, 1232, 'room', 150, secret=True)
items(FURY, [(2820, 1130)]); items(MED, [(2750, 1070), (2750, 1200)]); items(DYNA, [(2860, 1070), (2860, 1200)]); items(SHELLS, [(2820, 1070)])

# ---- ratusz ----
m.door_x(2800, 288, 352, kind='lock', wall='PMBRICK', lock=3)
m.area(2880, 160, 3360, 480, 'room', 150, ceil=160)
m.block(3040, 256, 3200, 304, 34, 'PMWOOD', on='room'); m.block(2930, 200, 2994, 250, 36, 'PMCRATE', on='room'); m.block(3250, 390, 3314, 440, 36, 'PMCRATE', on='room')
items(CANDLES, [(2900, 180), (3340, 180), (3340, 460), (2900, 460)]); items(MED, [(2920, 320), (3330, 320)]); items(SHELLS, [(3100, 440)]); items(ROUNDS, [(3100, 200)])
foes('s', [(3000, 400), (3260, 250)]); foes('k', [(3120, 400)]); foes('h', [(3180, 330)], NORMAL)
wave(6, (3120, 340, 150), [('s', 2910, 200), ('s', 3340, 200), ('l', 2910, 450), ('l', 3340, 450), ('k', 3120, 180, 0, HARD)], sight=False)

# ---- sala rady: Burmistrz ----
m.door_y(480, 3088, 3152, wall='PMWOOD')
m.area(2928, 560, 3440, 1040, 'room', 130, ceil=176)
for px, py in ((3040, 700), (3250, 700), (3040, 880), (3250, 880)): m.block(px, py, px+48, py+48, 176, 'PMBRICK', on='room')
for bx, by in ((2960, 600), (3360, 600), (2960, 960), (3360, 960)): m.block(bx, by, bx+64, by+56, 40, 'PMCRATE', on='room')
items(MED, [(2960, 800), (3400, 800), (3180, 590), (3180, 1010)]); items(SHELLS, [(3100, 1010), (3260, 590)]); items(ROUNDS, [(3400, 700), (3400, 900)]); items(CANDLES, [(2950, 580), (3420, 580), (2950, 1020), (3420, 1020)])
wave(7, (3180, 640, 130), [('y', 3340, 800), ('k', 3300, 620), ('k', 3300, 990), ('k', 3000, 620), ('k', 3000, 990), ('s', 3180, 800, 0, NORMAL), ('l', 3340, 620, 0, HARD), ('l', 3340, 990, 0, HARD)], sight=False)
m.door_x(3440, 768, 832, kind='bars', tag=30, wall='PMBRICK')
m.area(3520, 704, 3760, 896, 'room', 150, wall='PMBRICK')
items(CANDLES, [(3550, 730), (3550, 870)]); items(MED, [(3700, 800)])
m.exit_x = 3760

ok = m.check_reach('MAP07', ())
kp = [(t[0], t[1]) for t in m.things if t[2] == BRASSKEY][0]
assert ok(*kp), 'klucz nieosiagalny'
ok = m.check_reach('MAP07', (3, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP07', ())(3120, 340), 'ratusz dostepny bez klucza'
m.write('MAP07')
