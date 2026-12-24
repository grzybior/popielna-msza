# ----- MAP02: stacja bez nazwy (wykonywane z maps.py) -----
m = Map()
m.area(0, 0, 1664, 640, 'plat', 144)
for bx, by, w, h, z, t in ((224, 96, 96, 64, 48, 'PMCRATE'), (256, 160, 48, 48, 88, 'PMCRATE'), (576, 0, 64, 160, 64, 'PMCRATE'),
                           (640, 400, 128, 40, 28, 'PMSEAT'), (960, 240, 112, 96, 56, 'PMCRATE'), (1216, 480, 48, 160, 72, 'PMBRICK'),
                           (1360, 0, 64, 224, 112, 'PMBRICK'), (416, 320, 40, 40, 112, 'PMBRICK')):
    m.block(bx, by, bx+w, by+h, z, t, on='plat', light=144)
m.add(1, 64, 320, 0)
m.block(1010, 0, 1346, 8, 144, 'PMPERON', on='plat', light=160)   # malowidło: peron z pociągiem, którym przyjechaliśmy
for gx in (160, 520, 880, 1180, 1560): items(LANTERN, [(gx, 40), (gx, 600)])
# peron
foes('k', [(820, 180), (1160, 120), (1120, 560), (760, 560)]); foes('p', [(920, 580), (1140, 200)]); foes('k', [(860, 420)], HARD); foes('p', [(1120, 320)], NORMAL)
items(MED, [(120, 560), (1600, 600)]); items(ROUNDS, [(120, 80), (1300, 400)]); items(SHELLS, [(500, 40), (1100, 60), (1600, 40)])
wave(1, (800, 320, 200), [('k', 100, 80), ('k', 100, 560), ('p', 1500, 80), ('p', 1500, 560), ('w', 800, 320, 120, NORMAL), ('d', 1500, 320, 0, HARD)], sight=False)
# sekret 1: lampiarnia nad peronem
m.door_y(-80, 120, 184, kind='secret', wall='PMBRICK')
m.area(32, -320, 320, -80, 'room', 110, secret=True)
items(FURY, [(176, -280)]); items(MED, [(80, -120), (270, -120)]); items(SHELLS, [(80, -280), (270, -280)])
# nastawnia pomocnicza (normalne drzwi): przynęta z amunicją i wisielcami
m.door_y(-80, 800, 864, wall='PMBRICK')
m.area(640, -420, 1100, -80, 'room', 120)
m.block(700, -380, 760, -340, 40, 'PMCRATE', on='room'); m.block(980, -380, 1040, -340, 40, 'PMCRATE', on='room')
note(2, 870, -150); items(ROUNDS, [(670, -200), (1070, -200)]); items(SHELLS, [(670, -400), (1070, -400)]); items(MED, [(870, -400)]); items(CANDLES, [(740, -120), (1000, -120)])
foes('k', [(870, -300)]); foes('p', [(700, -200)])
wave(2, (870, -250, 100), [('w', 700, -300, 90), ('w', 1040, -300, 90), ('k', 870, -140), ('p', 1070, -300, 0, NORMAL)], sight=False)
# poczekalnia
m.door_y(640, 640, 704)
m.area(384, 720, 1024, 1104, 'room', 160)
for bx in (480, 640, 800):
    m.block(bx, 848, bx+96, 888, 28, 'PMSEAT', on='room'); m.block(bx, 976, bx+96, 1016, 28, 'PMSEAT', on='room')
foes('p', [(700, 800), (860, 930), (450, 1060)]); foes('k', [(940, 1060)]); foes('p', [(450, 800)], NORMAL)
items(MED, [(440, 760)]); items(ROUNDS, [(990, 760)]); items(SHELLS, [(440, 930)])
wave(3, (700, 920, 160), [('k', 420, 740), ('k', 1000, 740), ('p', 420, 1080), ('p', 1000, 1080), ('w', 700, 920, 100)], sight=False)
# kasa z kluczem (zasadzka przy podniesieniu)
m.door_x(1024, 880, 944)
m.area(1104, 768, 1424, 1088, 'room', 112)
m.block(1200, 880, 1264, 1088, 104, 'PMWOOD', on='room')
note(1, 1160, 1040); items(KEY, [(1340, 1040)]); items(MED, [(1340, 920)]); items(CANDLES, [(1130, 790), (1400, 790)])
foes('k', [(1360, 830)]); foes('p', [(1160, 1020)])
wave(4, (1340, 1000, 120), [('k', 1140, 800), ('k', 1400, 800), ('p', 1160, 1060), ('p', 1400, 940), ('w', 1340, 940, 90), ('d', 1130, 1060, 0, HARD)], sight=False)
# magazyn z zasadzką i sekretem
m.door_x(304, 880, 944)
m.area(48, 768, 304, 1056, 'room', 96)
m.block(112, 848, 176, 912, 56, 'PMCRATE', on='room')
foes('p', [(100, 1000)]); foes('k', [(250, 800)], NORMAL)
items(MED, [(80, 800)]); items(SHELLS, [(80, 1020)]); items(ROUNDS, [(260, 1020)])
m.door_y(1056, 120, 184, kind='secret', wall='PMBRICK')         # sekret 2
m.area(32, 1136, 320, 1344, 'room', 100, secret=True)
items(DYNA, [(80, 1190), (270, 1190)]); items(MED, [(80, 1300), (270, 1300)]); items(ROUNDS, [(176, 1250)])
# bagażownia pod poczekalnią
m.door_y(1104, 640, 704)
m.area(400, 1184, 1100, 1520, 'room', 128)
for bx, by in ((470, 1250), (470, 1420), (700, 1330), (930, 1250), (930, 1420)):
    m.block(bx, by, bx+80, by+50, 48, 'PMCRATE', on='room')
items(MED, [(430, 1210), (1060, 1480)]); items(SHELLS, [(600, 1210), (1060, 1210)]); items(ROUNDS, [(430, 1480), (800, 1480)]); items(CANDLES, [(430, 1360)])
foes('k', [(600, 1380), (850, 1260)]); foes('p', [(760, 1450)]); foes('w', [(1000, 1350)], NORMAL)
wave(5, (750, 1285, 150), [('k', 430, 1215), ('k', 1060, 1215), ('p', 430, 1500), ('p', 1060, 1500), ('w', 750, 1285, 100), ('d', 750, 1500, 0, HARD)], sight=False)
m.door_x(1100, 1380, 1444, kind='secret', wall='PMWOOD')      # sekret 3
m.area(1180, 1300, 1440, 1520, 'room', 100, secret=True)
items(DYNAMITE, [(1300, 1360)]); items(DYNA, [(1230, 1480), (1390, 1480)]); items(MED, [(1230, 1340), (1390, 1340)])
# nastawnia: Konduktor z pomocnikami
m.door_x(1664, 288, 352, kind='lock')
m.area(1744, 96, 2208, 544, 'room', 128)
for bx, by in ((1860, 160), (1860, 440), (2040, 160), (2040, 440)):
    m.block(bx, by, bx+60, by+50, 64, 'PMCRATE', on='room')
items(MED, [(1770, 120), (1770, 520)]); items(SHELLS, [(2170, 120), (2170, 520)]); items(ROUNDS, [(1770, 320), (2170, 320)]); items(CANDLES, [(1960, 130), (1960, 515)])
wave(6, (1830, 320, 90), [('c', 2120, 320), ('k', 2100, 140), ('k', 2150, 500), ('k', 1960, 320), ('p', 1960, 160, 0, NORMAL), ('p', 1960, 480, 0, NORMAL),
                         ('k', 1880, 120, 0, HARD)], sight=False)
m.door_x(2208, 288, 352, kind='bars', tag=30)
m.area(2288, 192, 2548, 448, 'room', 150)
items(CANDLES, [(2330, 220), (2330, 420)]); items(MED, [(2420, 320)])
m.exit_x = 2548

ok = m.check_reach('MAP02', ())
assert ok(*[(t[0], t[1]) for t in m.things if t[2] == KEY][0]), 'klucz nieosiagalny'
ok = m.check_reach('MAP02', (1, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
print('wrogowie MAP02:', [sum(1 for t in m.things if sk in t[4] and (t[2] in set(FIXED.values()) or t[2] == SPOT)) for sk in (2, 3, 4)])
m.write('MAP02')
