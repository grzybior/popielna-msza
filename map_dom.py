# ----- MAP05: zakład pogrzebowy Hollowaya (wykonywane z maps.py) -----
m = Map()
B = -96        # poziom piwnicy
# ---- ogród przed domem ----
m.area(0, 0, 768, 640, 'yard', 132)
m.add(1, 96, 320, 0)
items(TREE, [(80, 80), (80, 560), (700, 80), (700, 560)]); items(LANTERN, [(640, 240), (640, 400), (360, 60), (360, 580)])
items(CANDLES, [(200, 120), (200, 520)]); items(ANGEL, [(420, 150), (420, 490)]); items(CROSS, [(260, 300), (560, 100), (560, 540)])
note(1, 700, 300)
foes('k', [(520, 160), (520, 480), (360, 320)]); foes('p', [(600, 320), (440, 80)]); foes('k', [(300, 560)], NORMAL); foes('d', [(640, 580)], HARD)
items(MED, [(150, 560)]); items(ROUNDS, [(150, 80)]); items(SHELLS, [(660, 40)])
wave(1, (480, 320, 200), [('d', 700, 80), ('d', 700, 560), ('k', 60, 80), ('k', 60, 560), ('w', 480, 320, 100, NORMAL), ('p', 380, 600, 0, HARD)], sight=False)
m.door_y(640, 320, 384, kind='secret', wall='PMBRICK')                      # sekret 1: wrota trumienne
m.area(256, 720, 448, 912, 'room', 140, secret=True)
items(MED, [(300, 780), (400, 780)]); items(SHELLS, [(300, 870), (400, 870)]); items(DYNA, [(350, 830)])
m.door_x(768, 288, 352, wall='PMWOOD')

# ---- salon ----
m.area(848, 96, 1488, 544, 'room', 150, ceil=144)
for cx in (912, 1072, 1296):
    for cy in (150, 400):
        m.block(cx, cy, cx+96, cy+48, 28, 'PMWOOD', on='room')
items(CANDLES, [(870, 120), (1470, 120), (870, 520), (1470, 520)]); items(MED, [(900, 300), (1450, 300)]); items(ROUNDS, [(1170, 290)]); items(SHELLS, [(1170, 350)])
foes('p', [(1000, 330), (1380, 300), (1170, 110)]); foes('k', [(1170, 520), (1450, 450)]); foes('p', [(900, 480)], NORMAL); foes('k', [(1440, 130)], HARD)
wave(2, (1168, 320, 230), [('w', 960, 174, 0), ('w', 1344, 174, 0), ('w', 960, 424, 0), ('w', 1120, 424, 0, HARD), ('k', 870, 320), ('p', 1460, 320),
                          ('p', 1170, 520, 0, NORMAL)], sight=False)

# ---- kaplica pożegnań (północ) ----
m.door_y(16, 1104, 1168, wall='PMWOOD')
m.area(880, -448, 1456, 16, 'room', 150, ceil=176)
for by in (-380, -300, -220, -140, -60):
    m.block(928, by, 1040, by+28, 28, 'PMSEAT', on='room'); m.block(1296, by, 1408, by+28, 28, 'PMSEAT', on='room')
m.block(1104, -396, 1232, -356, 40, 'PMSTONE', on='room')      # ołtarz: 52 jednostki od ściany, da się przejść za nim
m.add(PLATE2, 1168, -376, 0, ALL)
items(CANDLES, [(900, -420), (1436, -420), (900, -20), (1436, -20)]); items(MED, [(1070, -30), (1270, -30)]); items(SHELLS, [(1170, -200)]); items(ROUNDS, [(900, -230), (1436, -230)])
foes('k', [(980, -420), (1356, -420)]); foes('p', [(1170, -250), (1170, -120)]); foes('k', [(980, -100)], NORMAL); foes('w', [(1360, -100)], HARD)
wave(3, (1168, -220, 210), [('w', 980, -340, 0), ('w', 1356, -340, 0), ('w', 980, -180, 0), ('k', 1170, -20), ('k', 900, -60), ('p', 1436, -60, 0, NORMAL)], sight=False)
m.door_y(-528, 1136, 1200, kind='secret', wall='PMWOOD')                   # sekret 2: za ołtarzem
m.area(1056, -800, 1280, -528, 'room', 150, secret=True)
items(FURY, [(1168, -750)]); items(MED, [(1100, -600), (1236, -600)]); items(DYNA, [(1100, -750), (1236, -750)])

# ---- biuro (wschód) ----
m.door_x(1488, 288, 352, wall='PMWOOD')
m.area(1568, 160, 2048, 480, 'room', 150, ceil=120)
m.block(1760, 256, 1888, 320, 32, 'PMWOOD', on='room'); m.block(1616, 180, 1680, 240, 36, 'PMCRATE', on='room'); m.block(1936, 400, 2000, 456, 36, 'PMCRATE', on='room')
m.add(LEDGER, 1824, 288, 0, ALL); note(2, 1700, 440)
items(CANDLES, [(1590, 190), (2030, 190), (2030, 450)]); items(MED, [(1600, 300)]); items(ROUNDS, [(2010, 300)]); items(SHELLS, [(1800, 440)])
foes('k', [(1700, 330), (1980, 220)]); foes('p', [(1860, 420)]); foes('k', [(1640, 440)], NORMAL)
wave(4, (1760, 340, 140), [('k', 1600, 200), ('p', 2020, 440), ('p', 1600, 440), ('k', 2020, 200, 0, HARD)], sight=False)
m.door_x(2048, 288, 352, kind='secret', wall='PMWOOD')                      # sekret 3: sejf
m.area(2128, 224, 2368, 416, 'room', 150, secret=True)
items(FURY, [(2330, 320)]); items(MED, [(2170, 260), (2170, 380)]); items(DYNA, [(2250, 260), (2250, 380)]); items(ROUNDS, [(2330, 250), (2330, 390)])

# ---- prosektorium ----
m.door_y(480, 1760, 1824, wall='PMWOOD')
m.area(1568, 560, 2048, 960, 'room', 160, wall='PMBRICK', ceil=120)
for tx, ty in ((1632, 640), (1904, 640), (1632, 800), (1904, 800)):
    m.block(tx, ty, tx+88, ty+56, 32, 'PMSTONE', on='room')
m.add(PLATE3, 1948, 668, 0, ALL)
items(CANDLES, [(1590, 580), (2030, 580), (1590, 940), (2030, 940)]); items(MED, [(1800, 600)]); items(SHELLS, [(1800, 940)]); items(ROUNDS, [(1600, 730), (2010, 730)])
foes('p', [(1780, 700), (1780, 860), (1700, 940)]); foes('k', [(1990, 900), (1640, 600)]); foes('p', [(2000, 760)], NORMAL); foes('w', [(1800, 780)], HARD)
wave(5, (1808, 760, 170), [('w', 1676, 668, 0), ('w', 1676, 828, 0), ('w', 1948, 828, 0), ('p', 1590, 940), ('p', 2020, 940), ('k', 1800, 590, 0, NORMAL), ('d', 1600, 760, 0, HARD)], sight=False)

# ---- warsztat (południe) ----
m.door_y(544, 1104, 1168, wall='PMWOOD')
m.area(880, 624, 1488, 1024, 'room', 140, ceil=120)
for bx, by in ((928, 688), (1296, 688), (928, 912), (1296, 912)):
    m.block(bx, by, bx+128, by+48, 36, 'PMWOOD', on='room')
m.add(PLATE1, 1360, 712, 0, ALL)
items(TOMMY, [(1184, 840)]); items(BONEKEY, [(1000, 990)]); items(CANDLES, [(900, 640), (1470, 640), (900, 1000), (1470, 1000)])
items(MED, [(1180, 680)]); items(SHELLS, [(1100, 990)]); items(ROUNDS, [(1380, 990)])
foes('k', [(1000, 760), (1400, 840), (1170, 960)]); foes('p', [(1220, 760)]); foes('p', [(1000, 860)], NORMAL); foes('d', [(1420, 650)], HARD)
wave(6, (1184, 840, 150), [('k', 900, 650), ('k', 1470, 650), ('p', 900, 1000, 0, NORMAL), ('p', 1470, 1000), ('w', 1184, 760, 0), ('d', 1184, 1000, 0, HARD)], sight=False)
m.door_x(1488, 768, 832, wall='PMWOOD')                                    # skrót do prosektorium

# ---- schody i piwnica ----
m.stairs_y(1024, 1120, 1248, 0, B, 160, kind='room', light=130, wall='PMBRICK')
m.door_y(1216, 1152, 1216, kind='lock', floor=B, wall='PMBRICK', lock=2)
m.area(944, 1296, 1424, 1808, 'room', 120, wall='PMBRICK', floor=B, ceil=96)
m.block(1088, 1472, 1280, 1600, B+56, 'PMBRICK', on='room')                # piec kremacyjny
for px, py in ((1000, 1360), (1344, 1360), (1000, 1720), (1344, 1720)):
    m.block(px, py, px+48, py+48, 96, 'PMBRICK', on='room')
items(CANDLES, [(970, 1320), (1400, 1320), (970, 1780), (1400, 1780)]); items(MED, [(1180, 1330), (1180, 1760)]); items(SHELLS, [(1010, 1540)]); items(ROUNDS, [(1360, 1540)]); items(DYNA, [(1180, 1440)])
note(3, 1180, 1690)
foes('w', [(1040, 1450), (1330, 1450), (1180, 1650)]); foes('k', [(1050, 1620), (1320, 1620)]); foes('p', [(1180, 1380)]); foes('d', [(1330, 1760)], NORMAL); foes('w', [(1040, 1760)], HARD)
wave(7, (1184, 1400, 180), [('w', 1060, 1500, 0), ('w', 1310, 1500, 0), ('d', 1060, 1760, 0), ('d', 1320, 1760, 0), ('k', 1000, 1330), ('k', 1400, 1330), ('p', 1180, 1780, 0, NORMAL), ('w', 1180, 1660, 0, HARD)], sight=False)
m.door_x(864, 1488, 1552, kind='secret', floor=B, wall='PMBRICK')            # sekret 4: piwniczka
m.area(624, 1408, 864, 1632, 'room', 150, floor=B, ceil=96, wall='PMBRICK', secret=True)
items(FURY, [(670, 1520)]); items(MED, [(700, 1450), (700, 1600)]); items(SHELLS, [(800, 1450), (800, 1600)]); items(DYNA, [(760, 1520)]); items(ROUNDS, [(670, 1450)])

# ---- chłodnia: Rzeźnik ----
m.door_x(1424, 1520, 1584, kind='bars', floor=B, tag=40, wall='PMBRICK')
m.area(1504, 1344, 2048, 1760, 'room', 170, floor=B, ceil=96, wall='PMBRICK')
for hx, hy in ((1600, 1400), (1600, 1680), (1800, 1400), (1800, 1680), (1920, 1540)):
    m.block(hx, hy, hx+40, hy+40, 96, 'PMSTONE', on='room')
items(MED, [(1530, 1370), (1530, 1730), (2020, 1370), (2020, 1730)]); items(SHELLS, [(1700, 1540), (1990, 1540)]); items(ROUNDS, [(1700, 1380), (1700, 1710)]); items(CANDLES, [(1530, 1550)])
foes('k', [(1700, 1470), (1700, 1620)]); foes('w', [(1900, 1440)], NORMAL)
wave(8, (1590, 1552, 120), [('r', 1960, 1552), ('k', 1900, 1380), ('k', 1900, 1720), ('p', 1760, 1470), ('p', 1760, 1620), ('w', 1700, 1550, 0, NORMAL),
                          ('d', 1960, 1400, 0, HARD), ('d', 1960, 1700, 0, HARD)], sight=False)
wave(30, None, [('w', 900, 150), ('w', 1450, 520), ('k', 950, 800), ('k', 1400, 800), ('w', 1170, 1000), ('p', 1790, 760)])
m.door_x(2048, 1520, 1584, kind='bars', floor=B, tag=30, wall='PMBRICK')
m.area(2128, 1456, 2368, 1648, 'room', 150, floor=B, ceil=96, wall='PMBRICK')
items(CANDLES, [(2160, 1480), (2160, 1620)]); items(MED, [(2300, 1552)])
m.exit_x = 2368

ok = m.check_reach('MAP05', ())
kp = [(t[0], t[1]) for t in m.things if t[2] == BONEKEY][0]
assert ok(*kp), 'klucz nieosiagalny'
ok = m.check_reach('MAP05', (2, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, PLATE1, PLATE2, PLATE3, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP05', ())(1180, 1400), 'piwnica dostepna bez klucza'
print('wrogowie MAP05:', [sum(1 for t in m.things if sk in t[4] and (t[2] in set(FIXED.values()) or t[2] == SPOT)) for sk in (2, 3, 4)])
m.write('MAP05')
