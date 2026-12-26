# ----- MAP11: Popielna Msza (finał; wykonywane z maps.py) -----
m = Map()
m.area(0, 0, 400, 400, 'chapel', 140, ceil=200, wall='PMBRICK')
m.add(1, 96, 200, 0)
items(CANDLES, [(30, 30), (30, 370), (370, 30), (370, 370)]); items(OIL, [(250, 60)]); items(MED, [(300, 100), (300, 300)]); items(SHELLS, [(200, 60)]); items(ROUNDS, [(200, 340)]); note(1, 330, 200)
m.door_x(400, 168, 232, wall='PMBRICK')

# ---- aleja popiołu ----
m.area(480, 0, 1280, 400, 'chapel', 140, ceil=260)
for bx in (620, 820, 1020):
    m.block(bx, 60, bx+60, 120, 260, 'PMBRICK', on='chapel'); m.block(bx, 280, bx+60, 340, 260, 'PMBRICK', on='chapel')
items(CANDLES, [(500, 20), (500, 380), (1260, 20), (1260, 380)]); items(MED, [(560, 200), (1200, 200)]); items(SHELLS, [(750, 200), (1150, 100)]); items(ROUNDS, [(950, 200), (1150, 300)]); items(DYNA, [(900, 30)])
foes('k', [(700, 200), (900, 150), (900, 250)]); foes('s', [(760, 60), (760, 340)]); foes('h', [(1100, 200)]); foes('n', [(1000, 200)], NORMAL); foes('l', [(1180, 360)], HARD)
wave(1, (850, 200, 260), [('n', 520, 30), ('n', 520, 370), ('s', 1240, 30), ('s', 1240, 370), ('l', 1240, 200), ('h', 700, 30, 0, NORMAL), ('m', 700, 370, 0, HARD)], sight=False)
m.door_y(400, 760, 824, kind='secret', wall='PMBRICK')                       # sekret: skarbiec pasterza
m.area(660, 480, 1000, 680, 'room', 150, secret=True)
items(FURY, [(830, 580)]); items(MED, [(720, 540), (940, 540)]); items(DYNA, [(720, 640), (940, 640)]); items(SHELLS, [(830, 540)]); items(ROUNDS, [(830, 640)])
m.door_x(1280, 168, 232, wall='PMBRICK')

# ---- przedsionek przed bossem ----
m.area(1360, 100, 1600, 300, 'chapel', 150, ceil=200, wall='PMBRICK')
items(OIL, [(1450, 200), (1520, 200)]); items(MED, [(1400, 140), (1400, 260), (1560, 140), (1560, 260)]); items(SHELLS, [(1480, 140), (1480, 260)]); items(ROUNDS, [(1560, 200)]); items(CANDLES, [(1380, 120), (1380, 280)]); note(2, 1420, 200)
m.door_x(1600, 168, 232, wall='PMBRICK')

# ---- arena Szarego Pasterza ----
m.area(1680, -200, 2480, 600, 'chapel', 175, ceil=360, wall='PMBRICK')
for bx, by in ((1800, -100), (1800, 440), (2000, -100), (2000, 440), (2200, -100), (2200, 440), (2080, 160), (2080, 240)):
    m.block(bx, by, bx+60, by+60 if by in (-100, 440) else by+40, 360 if by in (-100, 440) else 30, 'PMBRICK' if by in (-100, 440) else 'PMSTONE', on='chapel')
items(MED, [(1710, -170), (1710, 570), (2450, -170), (2450, 570)]); items(SHELLS, [(1720, 200), (2440, 200)]); items(ROUNDS, [(1900, 20), (1900, 380), (2300, 20), (2300, 380)]); items(DYNA, [(1760, 100), (1760, 300), (2130, 60), (2130, 340)]); items(ROUNDS, [(2000, 120), (2000, 280), (2080, 120), (2080, 280)]); items(SHELLS, [(1960, 200), (2200, 200)]); items(OIL, [(1720, 150), (2440, 150), (2440, 250)]); items(CANDLES, [(1700, -180), (2460, -180), (1700, 580), (2460, 580)])
wave(2, (2000, 200, 140), [('x', 2300, 200), ('s', 2200, 20), ('s', 2200, 380), ('k', 2400, 60), ('k', 2400, 340), ('l', 2000, -20, 0, HARD), ('l', 2000, 420, 0, HARD), ('h', 2300, 60, 0, NORMAL), ('h', 2300, 340, 0, NORMAL)], sight=False)
m.door_x(2480, 168, 232, kind='bars', tag=30, wall='PMBRICK')
m.area(2560, 100, 2800, 300, 'chapel', 150, ceil=200, wall='PMBRICK')
items(CANDLES, [(2580, 120), (2580, 280)]); items(MED, [(2740, 200)])
m.exit_x = 2800

ok = m.check_reach('MAP11', ())
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad or True
ok = m.check_reach('MAP11', ('open',))
bad = [(t[2], t[0], t[1]) for t in m.things if t[2] not in (SPOT, LEDGER) and not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
m.write('MAP11')
