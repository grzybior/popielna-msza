# wspólne stałe i funkcje pomocnicze map (wykonywane z maps.py)
BELL, HANGED, DOG, DIGGER, SPOT, TRIG, HAND = 15008, 15009, 15010, 15011, 15012, 15013, 15014
CRACK, BONEKEY, BRASSKEY, SHOTGUN, DYNAMITE, DYNA, FURY, FORK = 15015, 15016, 15017, 15018, 15019, 15020, 15021, 15022
TREE, CROSS, ANGEL, LANTERN, CANDLES = 15023, 15024, 15025, 15026, 15027
DROWNED, STATIONM = 15035, 15036
WAILER, MIMIC, SHADE, SURGEON, BELLMAN, MAYOR, DOCTOR, BONELING, OSSUARY, SHEPHERD = 15037, 15038, 15039, 15040, 15041, 15042, 15043, 15044, 15045, 15046
BUTCHER, NOTE, LEDGER, PLATE1, PLATE2, PLATE3, TOMMY = 15028, 15029, 15030, 15031, 15032, 15033, 15034
MOB = {'k': 0, 'p': 1, 'c': 2, 'w': 3, 'd': 4, 'g': 5, 'r': 6, 't': 7, 'z': 8, 'l': 9, 'm': 10, 's': 11, 'h': 12, 'b': 13, 'y': 14, 'j': 15, 'n': 16, 'o': 17, 'x': 18}          # kultysta, pasażer, konduktor, wisielec, pies
FIXED = {'k': CULT, 'p': PASS, 'c': BOSS, 'w': HANGED, 'd': DOG, 'r': BUTCHER, 't': DROWNED, 'z': STATIONM, 'l': WAILER, 'm': MIMIC, 's': SHADE, 'h': SURGEON, 'b': BELLMAN, 'y': MAYOR, 'j': DOCTOR, 'n': BONELING, 'o': OSSUARY, 'x': SHEPHERD}
ALL = (1, 2, 3, 4, 5)

def put(code, x, y, sk=ALL, angle=180): m.add(FIXED[code], x, y, angle, sk)
def foes(code, pts, sk=ALL):
    for x, y in pts: put(code, x, y, sk)
_med = [0]
def items(typ, pts, sk=ALL):
    for x, y in pts:
        if typ == MED:           # balans: co druga apteczka mniej (poza pierwszą w poziomie)
            _med[0] += 1
            if _med[0] % 2 == 0: continue
        m.add(typ, x, y, 0, sk)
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

def note(i, x, y): m.add(NOTE, x, y, 0, ALL, (i,))

KOLK, KADZ, OIL = 15047, 15048, 15049
