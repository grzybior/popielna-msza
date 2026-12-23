# ----- MAP01: nocny pociąg (wykonywane z maps.py) -----
m = Map(); W = 704; X = lambda n: n*(W+80)
LIGHTS = (176, 168, 140, 160, 128, 112)
for n in range(6):
    x = X(n)
    m.area(x, 0, x+W, 192, 'car', LIGHTS[n])
    if n < 5:
        kind, tag = ('lock', 0) if n == 3 else (('bars', 31) if n == 4 else ('door', 0))
        m.door_x(x+W, 64, 128, kind=kind, light=LIGHTS[n], tag=tag, lock=1)
m.add(1, 64, 96, 0)

# ---- wagon 1: przedziały (spokojny początek) ----
x = X(0)
for bx in (176, 352, 528):
    m.block(x+bx, 0, x+bx+16, 56, 88, 'PMWOOD'); m.block(x+bx, 136, x+bx+16, 192, 88, 'PMWOOD')
    m.block(x+bx+32, 0, x+bx+88, 40, 28, 'PMSEAT'); m.block(x+bx+32, 152, x+bx+88, 192, 28, 'PMSEAT')
foes('p', [(x+464, 96), (x+250, 96)]); foes('p', [(x+640, 64)], NORMAL); foes('k', [(x+620, 120)], HARD)
items(ROUNDS, [(x+292, 40)]); items(SHELLS, [(x+464, 152)]); items(MED, [(x+130, 30)])
wave(1, (x+330, 96, 170), [('p', x+40, 40, 0, NORMAL), ('p', x+650, 150), ('k', x+650, 40, 0, HARD)], sight=False)
# sekret 1: skrytka z bagażem pod przedziałem
m.door_y(192, 632, 696, kind='secret', wall='PMWOOD')
m.area(x+520, 272, x+720, 432, 'room', 100, secret=True)
items(MED, [(x+560, 330), (x+680, 330)]); items(SHELLS, [(x+560, 400), (x+680, 400)]); items(ROUNDS, [(x+620, 380)])

# ---- wagon 2: ławki, rewolwer, przedział konduktora ----
x = X(1)
for bx in (144, 272, 400, 528):
    m.block(x+bx, 0, x+bx+40, 64, 28, 'PMSEAT'); m.block(x+bx, 128, x+bx+40, 192, 28, 'PMSEAT')
note(1, x+300, -150); items(REV, [(x+232, 96)]); items(MED, [(x+360, 160)])
foes('p', [(x+360, 96), (x+600, 96)], ALL); foes('k', [(x+488, 40), (x+640, 150)]); foes('p', [(x+480, 150)], HARD)
wave(2, (x+300, 96, 150), [('k', x+40, 40), ('k', x+40, 150), ('p', x+660, 96), ('p', x+660, 40, 0, NORMAL)], sight=False)
m.door_y(-80, x+300, x+364, wall='PMWOOD')
m.area(x+220, -300, x+440, -80, 'room', 100)
items(CANDLES, [(x+240, -280), (x+420, -280)]); items(ROUNDS, [(x+260, -120), (x+340, -250)]); items(MED, [(x+400, -120)])
foes('k', [(x+330, -260)])

# ---- wagon 3: sypialny, zasadzka z obu stron ----
x = X(2)
for i, bx in enumerate((128, 272, 416, 560)):
    y = 0 if i % 2 == 0 else 96
    m.block(x+bx, y, x+bx+64, y+96, 40, 'PMSEAT')
foes('k', [(x+232, 150), (x+520, 150)]); foes('p', [(x+376, 48), (x+656, 48)], ALL)
items(MED, [(x+232, 40)]); items(SHELLS, [(x+376, 150), (x+660, 150)]); items(ROUNDS, [(x+100, 150)])
wave(3, (x+370, 96, 190), [('p', x+40, 96), ('p', x+690, 96), ('k', x+60, 40), ('k', x+650, 150), ('w', x+370, 96, 70, NORMAL),
                           ('d', x+40, 150, 0, HARD)], sight=False)
m.door_y(192, x+450, x+514, wall='PMWOOD')
m.area(x+380, 272, x+640, 420, 'room', 96)
items(CANDLES, [(x+400, 290)]); items(MED, [(x+600, 300)]); items(SHELLS, [(x+400, 390), (x+620, 390)]); foes('p', [(x+510, 350)])

# ---- wagon 4: restauracyjny; klucz w kuchni, spiżarnia z sekretem ----
x = X(3)
for bx, y in ((160, 24), (160, 132), (304, 76), (536, 24), (448, 132), (600, 76)):    # skrzynie nie zastawiają drzwi sekretu (x+450..514, północ)
    m.block(x+bx, y, x+bx+36, y+36, 28, 'PMCRATE')
foes('p', [(x+256, 96), (x+400, 40), (x+400, 152)]); foes('k', [(x+528, 96), (x+660, 40), (x+660, 152)])
items(ROUNDS, [(x+320, 160)]); items(MED, [(x+320, 32)])
wave(4, (x+400, 96, 150), [('k', x+40, 40), ('k', x+40, 150), ('p', x+700, 96), ('w', x+400, 96, 70)], sight=False)
m.door_y(192, x+200, x+264, wall='PMWOOD')                # kuchnia
m.area(x+100, 272, x+560, 540, 'room', 120)
m.block(x+130, 300, x+210, 340, 40, 'PMCRATE', on='room'); m.block(x+400, 300, x+520, 340, 40, 'PMCRATE', on='room')
m.block(x+130, 470, x+210, 510, 40, 'PMCRATE', on='room'); m.block(x+400, 470, x+520, 510, 40, 'PMCRATE', on='room')
note(2, x+330, 400); items(KEY, [(x+330, 500)]); items(CANDLES, [(x+120, 420), (x+540, 420)]); items(MED, [(x+250, 300)]); items(SHELLS, [(x+470, 400)])
foes('p', [(x+300, 330)]); foes('k', [(x+450, 420)], NORMAL)
wave(5, (x+330, 420, 110), [('p', x+130, 420), ('p', x+540, 440), ('k', x+330, 300), ('w', x+330, 420, 70), ('p', x+260, 520, 0, HARD)], sight=False)
m.door_y(-80, x+450, x+514, kind='secret', wall='PMWOOD')      # sekret 2: spiżarnia
m.area(x+370, -300, x+590, -80, 'room', 100, secret=True)
items(FURY, [(x+480, -260)]); items(MED, [(x+400, -120), (x+560, -120)]); items(DYNA, [(x+400, -260), (x+560, -260)])

# ---- wagon 5: pocztowy, skrzynie, sortownia, sekret z dynamitem ----
x = X(4)
for bx, y, w, h, z in ((128, 0, 96, 88, 56), (288, 104, 80, 88, 88), (416, 0, 64, 80, 40), (544, 112, 88, 80, 56)):
    m.block(x+bx, y, x+bx+w, y+h, z, 'PMCRATE')
foes('k', [(x+260, 40), (x+400, 150), (x+660, 56)]); foes('p', [(x+520, 56)]); foes('p', [(x+240, 150)], NORMAL)
items(SHELLS, [(x+170, 140)]); items(ROUNDS, [(x+448, 130)]); items(MED, [(x+600, 40)])
wave(6, (x+250, 60, 150), [('k', x+40, 40), ('k', x+40, 150), ('p', x+680, 40), ('w', x+330, 60, 70), ('k', x+680, 150, 0, NORMAL)], sight=False)
m.door_y(-80, x+330, x+394, kind='secret', wall='PMWOOD')       # sekret 3: skrytka listonosza
m.area(x+250, -300, x+470, -80, 'room', 100, secret=True)
note(3, x+360, -150); items(DYNAMITE, [(x+360, -260)]); items(DYNA, [(x+290, -200), (x+430, -200)]); items(MED, [(x+290, -120), (x+430, -120)])
m.door_y(192, x+450, x+514, wall='PMWOOD')                     # sortownia
m.area(x+330, 272, x+640, 500, 'room', 112)
m.block(x+360, 300, x+420, 330, 40, 'PMCRATE', on='room'); m.block(x+540, 440, x+600, 470, 40, 'PMCRATE', on='room')
items(SHELLS, [(x+380, 460), (x+620, 300)]); items(ROUNDS, [(x+470, 300)]); items(MED, [(x+620, 470)]); foes('k', [(x+470, 400)]); foes('p', [(x+380, 420)])
wave(7, (x+470, 390, 100), [('k', x+370, 380), ('p', x+620, 290), ('p', x+620, 480, 0, HARD)], sight=False)
wave(8, (x+620, 60, 90), [], open_=31, sight=False)         # krata do wagonu bagażowego otwiera się

# ---- wagon 6: bagażowy, arena Konduktora ----
x = X(5)
for bx, y in ((160, 40), (160, 112), (352, 0), (352, 152), (480, 76)):
    m.block(x+bx, y, x+bx+48, y+40, 56, 'PMCRATE')
items(MED, [(x+100, 40), (x+620, 20)]); items(SHELLS, [(x+100, 150), (x+620, 170)]); items(ROUNDS, [(x+100, 96)]); items(DYNA, [(x+250, 20)])
foes('k', [(x+300, 96), (x+430, 48)], ALL)
wave(9, (x+130, 96, 144), [('c', x+620, 96), ('k', x+560, 40), ('k', x+560, 150), ('k', x+420, 160), ('p', x+620, 40, 0, NORMAL),
                         ('p', x+620, 150, 0, NORMAL), ('k', x+300, 20, 0, HARD)], close=31, sight=False)
wave(10, None, [('p', x+40, 96), ('p', x+120, 30), ('p', x+120, 160), ('k', x+620, 30), ('k', x+620, 160), ('w', x+330, 96, 60, NORMAL),
                ('d', x+120, 96, 0, HARD)])
m.door_x(x+W, 64, 128, kind='bars', tag=30)
m.area(x+W+80, 0, x+W+300, 192, 'car', 150)
items(CANDLES, [(x+W+120, 20), (x+W+120, 170)]); items(MED, [(x+W+180, 96)])
m.exit_x = x+W+300

ok = m.check_reach('MAP01', ())
key = [(t[0], t[1]) for t in m.things if t[2] == KEY]
assert all(ok(*p) for p in key), 'klucz nieosiagalny'
ok = m.check_reach('MAP01', (1, 'open'))
bad = [(t[2], t[0], t[1]) for t in m.things if not ok(t[0], t[1])]
assert not bad, ('nieosiagalne', bad)
assert not m.check_reach('MAP01', ())(X(4)+100, 96), 'wagon 5 dostepny bez klucza'
print('wrogowie MAP01:', [sum(1 for t in m.things if sk in t[4] and (t[2] in set(FIXED.values()) or t[2] == SPOT)) for sk in (2, 3, 4)])
m.write('MAP01')
