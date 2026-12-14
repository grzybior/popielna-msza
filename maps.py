# Mapy z prostokątów: późniejszy prostokąt nadpisuje wcześniejszy.
KINDS = {  # podłoga, sufit, ściana, flat podłogi, flat sufitu
    'car':   (0, 88, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'room':  (0, 104, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'plat':  (0, 200, 'PMBRICK', 'PMCOBBLE', 'F_SKY1'),
    'link':  (0, 80, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'door':  (0, 0, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'lock':  (0, 0, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'gate':  (0, 0, 'PMBRICK', 'PMCOBBLE', 'PMCEIL'),
    'grave': (0, 240, 'PMBRICK', 'PMDIRT', 'F_SKY1'),
}
def thing_block(name, d):
    f = lambda v: ('true' if v else 'false') if isinstance(v, bool) else (f'"{v}"' if isinstance(v, str) else str(v))
    return name + '{' + ''.join(f'{k}={f(v)};' for k, v in d.items()) + '}\n'

class Map:
    def __init__(self): self.sectors = []; self.rects = []; self.things = []; self.exit_x = None
    def area(self, x1, y1, x2, y2, kind, light=160, wall=None):
        f, c, w, ff, cf = KINDS[kind]
        self.sectors.append(dict(floor=f, ceil=c, light=light, kind=kind, wall=wall or w, ff=ff, cf=cf, side=None))
        self.rects.append((x1, y1, x2, y2, len(self.sectors)-1))
    def block(self, x1, y1, x2, y2, height, tex, on='car', light=150):
        f, c, w, ff, cf = KINDS[on]
        self.sectors.append(dict(floor=height, ceil=c, light=light, kind=on, wall=w, ff='PMFLOOR', cf=cf, side=tex))
        self.rects.append((x1, y1, x2, y2, len(self.sectors)-1))
    def door_x(self, x, y1, y2, kind='door', light=128):   # przejście w poziomie, 80 jednostek
        self.area(x, y1, x+32, y2, 'link', light); self.area(x+32, y1, x+48, y2, kind, light); self.area(x+48, y1, x+80, y2, 'link', light)
    def door_y(self, y, x1, x2, kind='door', light=128):   # przejście w pionie
        self.area(x1, y, x2, y+32, 'link', light); self.area(x1, y+32, x2, y+48, kind, light); self.area(x1, y+48, x2, y+80, 'link', light)
    def add(self, typ, x, y, angle=180, skills=(1, 2, 3, 4, 5)): self.things.append((x, y, typ, angle, skills))

    def write(self, name):
        S, R = self.sectors, self.rects
        xs = sorted({v for r in R for v in (r[0], r[2])}); ys = sorted({v for r in R for v in (r[1], r[3])})
        def cell(i, j):
            if i < 0 or j < 0 or i >= len(xs)-1 or j >= len(ys)-1: return None
            cx, cy = (xs[i]+xs[i+1])/2, (ys[j]+ys[j+1])/2; hit = None
            for r in R:
                if r[0] < cx < r[2] and r[1] < cy < r[3]: hit = r[4]
            return hit
        verts, vid, sides, lines = [], {}, [], []
        def v(p):
            if p not in vid: vid[p] = len(verts); verts.append(p)
            return vid[p]
        def isdoor(s): return S[s]['kind'] in ('door', 'lock', 'gate') and S[s]['side'] is None
        edges = []
        def line(p1, p2, right, left):
            if right is None or (left is not None and isdoor(right)): p1, p2, right, left = p2, p1, left, right
            edges.append((p1, p2, right, left))
        def build(p1, p2, right, left, special_tex=None):
            L = dict(v1=v(p1), v2=v(p2))
            # przesunięcie liczone ze współrzędnych świata, żeby wzór szedł ciągiem
            along = p1[0] if p1[1] == p2[1] else p1[1]
            off = int(along if (p2[0] > p1[0] or p2[1] > p1[1]) else -along) % 128
            if left is None:
                sec = S[right]
                # ściana za niską ławką czy skrzynią to nadal ściana pomieszczenia
                tex = sec['side'] if sec['side'] and sec['floor'] >= sec['ceil'] else sec['wall']
                side = dict(sector=right, texturemiddle=tex, offsetx=off)
                if special_tex:
                    side.update(texturemiddle=special_tex, offsetx=0)
                    if special_tex == 'PMEXIT': L.update(special=243, playeruse=True, playerpush=True)
                if isdoor(right): L['dontpegbottom'] = True
                sides.append(side); L.update(sidefront=len(sides)-1, blocking=True)
            else:
                a, b = S[right], S[left]
                low = a if a['floor'] > b['floor'] else b
                lower = low['side'] or low['wall']
                top = a if a['ceil'] < b['ceil'] else b
                other = b if top is a else a
                upper = other['wall']
                if isdoor(left): upper = 'PMLOCK' if S[left]['kind'] == 'lock' else 'PMDOOR'
                if isdoor(left): upper = {'gate': 'PMLOCK', 'lock': 'PMLOCK'}.get(S[left]['kind'], 'PMDOOR')
                for s in (right, left):
                    sides.append(dict(sector=s, texturetop=upper, texturebottom=lower, offsetx=0 if isdoor(left) else off))
                L.update(sidefront=len(sides)-2, sideback=len(sides)-1, twosided=True)
                if isdoor(left) and S[left]['kind'] != 'gate':
                    locked = S[left]['kind'] == 'lock'
                    L.update(special=13 if locked else 12, arg0=0, arg1=24, arg2=200, arg3=1 if locked else 0,
                             playeruse=True, playerpush=True, repeatspecial=True)
                    if not locked: L.update(monsteruse=True)
            lines.append(L)
        for j in range(len(ys)):
            for i in range(len(xs)-1):
                a, b = cell(i, j), cell(i, j-1)
                if a != b: line((xs[i], ys[j]), (xs[i+1], ys[j]), b, a)
        for i in range(len(xs)):
            for j in range(len(ys)-1):
                e, w = cell(i, j), cell(i-1, j)
                if e != w: line((xs[i], ys[j]), (xs[i], ys[j+1]), e, w)

        # scalanie odcinków leżących na jednej prostej między tymi samymi sektorami
        groups = {}
        for p1, p2, r_, l_ in edges:
            horiz = p1[1] == p2[1]; axis = 0 if horiz else 1
            key = (horiz, p1[1-axis], r_, l_, p2[axis] > p1[axis])
            groups.setdefault(key, []).append(sorted((p1[axis], p2[axis])))
        for (horiz, fixed, r_, l_, forward), spans in groups.items():
            spans.sort(); merged = [spans[0]]
            for a0, a1 in spans[1:]:
                if a0 == merged[-1][1]: merged[-1][1] = a1
                else: merged.append([a0, a1])
            for a0, a1 in merged:
                # fragmenty specjalne (okna, przełącznik) wstawiane w całości, nigdy przycięte
                cuts = []
                if l_ is None and horiz and S[r_]['kind'] == 'car' and not S[r_]['side'] and a1-a0 >= 88:
                    n = max(1, (a1-a0)//176); slot = (a1-a0)/n
                    cuts = [(int(a0+slot*i+slot/2-40), 80, 'PMWIND') for i in range(n)]
                if l_ is None and not horiz and fixed == self.exit_x and a1-a0 >= 64:
                    cuts = [((a0+a1)//2-32, 64, 'PMEXIT')]
                pieces = []; pos = a0
                for c, width, tex in cuts:
                    if c > pos: pieces.append((pos, c, None))
                    pieces.append((c, c+width, tex)); pos = c+width
                if pos < a1: pieces.append((pos, a1, None))
                for b0, b1, tex in pieces:
                    s0, s1 = (b0, b1) if forward else (b1, b0)
                    p = (s0, fixed) if horiz else (fixed, s0); q = (s1, fixed) if horiz else (fixed, s1)
                    build(p, q, r_, l_, tex)
        used = {s['sector'] for s in sides}
        remap = {old: n for n, old in enumerate(sorted(used))}
        tags = {remap[old]: 7 for old in used if S[old]['kind'] == 'gate' and isdoor(old)}
        for s in sides: s['sector'] = remap[s['sector']]
        t = 'namespace="zdoom";\n'
        for p in verts: t += thing_block('vertex', dict(x=float(p[0]), y=float(p[1])))
        for old in sorted(used):
            s = S[old]
            d = dict(heightfloor=s['floor'], heightceiling=s['ceil'],
                     texturefloor=(s['side'] if s['side'] else s['ff']), textureceiling=s['cf'], lightlevel=s['light'])
            if remap[old] in tags: d['id'] = tags[remap[old]]
            t += thing_block('sector', d)
        for s in sides: t += thing_block('sidedef', s)
        for L in lines: t += thing_block('linedef', L)
        for x, y, typ, ang, skills in self.things:
            # przedmiot lub wróg musi stać na wolnej podłodze
            for dx in (-18, 0, 18):
                for dy in (-18, 0, 18):
                    hit = None
                    for r in R:
                        if r[0] < x+dx+.1 < r[2] and r[1] < y+dy+.1 < r[3]: hit = S[r[4]]
                    assert hit and hit['floor'] == 0 and hit['ceil'] >= 80, (name, 'zly punkt', typ, x, y)
            d = dict(x=float(x), y=float(y), type=typ, angle=ang, single=True, coop=True, dm=True)
            for k in skills: d[f'skill{k}'] = True
            t += thing_block('thing', d)
        lumps = [(name, b''), ('TEXTMAP', t.encode()), ('ENDMAP', b'')]
        body = b''; dirb = b''
        for n, data in lumps:
            dirb += struct.pack('<ii8s', 12+len(body), len(data), n.encode()); body += data
        open(f'pk3/maps/{name}.wad', 'wb').write(struct.pack('<4sii', b'PWAD', len(lumps), 12+len(body))+body+dirb)
        print(name, len(used), 'sektorow', len(lines), 'linii', len(self.things), 'obiektow')

CULT, MED, ROUNDS, SHELLS, PASS, BOSS, REV, KEY = 15000, 15001, 15002, 15003, 15004, 15005, 15006, 15007
NORMAL, HARD = (2, 3, 4, 5), (4, 5)

# ----- MAP01: sześć wagonów -----
m = Map(); W = 704
for n, light in enumerate((176, 168, 140, 160, 128, 120)):
    x = n*(W+80)
    m.area(x, 0, x+W, 192, 'car', light)
    if n < 5: m.door_x(x+W, 64, 128, light=light)
    if n == 0:      # przedziały
        for bx in (176, 352, 528):
            m.block(x+bx, 0, x+bx+16, 56, 88, 'PMWOOD'); m.block(x+bx, 136, x+bx+16, 192, 88, 'PMWOOD')
            m.block(x+bx+32, 0, x+bx+88, 40, 28, 'PMSEAT'); m.block(x+bx+32, 152, x+bx+88, 192, 28, 'PMSEAT')
        m.add(1, x+64, 96, 0); m.add(PASS, x+464, 96); m.add(PASS, x+640, 64, skills=NORMAL)
        m.add(ROUNDS, x+292, 40); m.add(SHELLS, x+464, 152)
    if n == 1:      # wagon z ławkami, rewolwer
        for bx in (144, 272, 400, 528):
            m.block(x+bx, 0, x+bx+40, 64, 28, 'PMSEAT'); m.block(x+bx, 128, x+bx+40, 192, 28, 'PMSEAT')
        m.add(REV, x+232, 96)
        m.add(PASS, x+360, 96); m.add(CULT, x+488, 40); m.add(CULT, x+640, 150)
        m.add(PASS, x+600, 96, skills=HARD); m.add(MED, x+360, 160)
    if n == 2:      # sypialny
        for i, bx in enumerate((128, 272, 416, 560)):
            y = 0 if i % 2 == 0 else 96
            m.block(x+bx, y, x+bx+64, y+96, 40, 'PMSEAT')
        m.add(CULT, x+232, 150); m.add(PASS, x+376, 48); m.add(CULT, x+520, 150); m.add(PASS, x+656, 48, skills=NORMAL)
        m.add(MED, x+232, 40); m.add(SHELLS, x+376, 150)
    if n == 3:      # restauracyjny
        for bx, y in ((160, 24), (160, 132), (304, 76), (448, 24), (448, 132), (576, 76)):
            m.block(x+bx, y, x+bx+36, y+36, 28, 'PMCRATE')
        m.add(PASS, x+256, 96); m.add(PASS, x+400, 40); m.add(PASS, x+400, 152, skills=NORMAL)
        m.add(CULT, x+528, 96); m.add(CULT, x+660, 40); m.add(CULT, x+660, 152, skills=HARD)
        m.add(ROUNDS, x+320, 160); m.add(MED, x+320, 32)
    if n == 4:      # pocztowy: skrzynie jako osłony
        for bx, y, w, h, z in ((128, 0, 96, 88, 56), (288, 104, 80, 88, 88), (416, 0, 64, 80, 40), (544, 112, 88, 80, 56)):
            m.block(x+bx, y, x+bx+w, y+h, z, 'PMCRATE')
        m.add(CULT, x+260, 40); m.add(CULT, x+400, 150); m.add(PASS, x+520, 56); m.add(CULT, x+660, 56)
        m.add(PASS, x+240, 150, skills=NORMAL)
        m.add(SHELLS, x+170, 140); m.add(ROUNDS, x+448, 130); m.add(MED, x+600, 40)
    if n == 5:      # bagażowy: finał pociągu
        for bx, y in ((160, 40), (160, 112), (352, 0), (352, 152), (480, 76)):
            m.block(x+bx, y, x+bx+48, y+40, 56, 'PMCRATE')
        for px, py in ((300, 96), (430, 48), (430, 148), (600, 40), (600, 152), (660, 96)):
            m.add(CULT, x+px, py)
        m.add(PASS, x+270, 40, skills=NORMAL); m.add(PASS, x+270, 150, skills=NORMAL)
        m.add(MED, x+100, 40); m.add(SHELLS, x+100, 150); m.add(ROUNDS, x+100, 96)
        m.exit_x = x+W
m.write('MAP01')

# ----- MAP02: stacja -----
m = Map()
m.area(0, 0, 1664, 640, 'plat', 144)
for bx, by, w, h, z, t in ((224, 96, 96, 64, 48, 'PMCRATE'), (256, 160, 48, 48, 88, 'PMCRATE'), (576, 0, 64, 160, 64, 'PMCRATE'),
                           (640, 400, 128, 40, 28, 'PMSEAT'), (960, 240, 112, 96, 56, 'PMCRATE'), (1216, 480, 48, 160, 72, 'PMBRICK'),
                           (1360, 0, 64, 224, 112, 'PMBRICK'), (416, 320, 40, 40, 112, 'PMBRICK')):
    m.block(bx, by, bx+w, by+h, z, t, on='plat', light=144)
# poczekalnia z kasą i magazynem
m.door_y(640, 640, 704)
m.area(384, 720, 1024, 1104, 'room', 160)
for bx in (480, 640, 800):
    m.block(bx, 848, bx+96, 888, 28, 'PMSEAT', on='room'); m.block(bx, 976, bx+96, 1016, 28, 'PMSEAT', on='room')
m.door_x(1024, 880, 944)
m.area(1104, 768, 1424, 1088, 'room', 112)
m.block(1200, 880, 1264, 1088, 104, 'PMWOOD', on='room')
m.door_x(304, 880, 944)
m.area(48, 768, 304, 1056, 'room', 96)
m.block(112, 848, 176, 912, 56, 'PMCRATE', on='room')
# nastawnia za zamkniętymi drzwiami
m.door_x(1664, 288, 352, kind='lock')
m.area(1744, 176, 2064, 464, 'room', 128); m.exit_x = 2064
m.add(1, 64, 320, 0)
for typ, px, py, sk in ((CULT, 820, 180, None), (CULT, 760, 560, None), (PASS, 920, 580, None), (PASS, 1140, 200, None),
                        (CULT, 1160, 120, None), (CULT, 1120, 560, None), (PASS, 1120, 320, NORMAL), (CULT, 860, 420, HARD),
                        (PASS, 700, 800, None), (PASS, 860, 930, None), (CULT, 940, 1060, None), (CULT, 450, 1060, NORMAL),
                        (CULT, 1360, 830, None), (PASS, 1160, 1020, None), (PASS, 100, 1000, None), (CULT, 250, 800, NORMAL),
                        (BOSS, 1536, 320, None), (CULT, 1520, 120, NORMAL), (CULT, 1520, 540, NORMAL)):
    m.add(typ, px, py, 180, sk or (1, 2, 3, 4, 5))
for typ, px, py in ((MED, 120, 560), (ROUNDS, 120, 80), (SHELLS, 500, 40), (MED, 440, 760), (ROUNDS, 990, 760), (SHELLS, 440, 930),
                    (MED, 80, 800), (SHELLS, 80, 1020), (ROUNDS, 260, 1020), (KEY, 1340, 1040), (MED, 1340, 920),
                    (SHELLS, 1100, 60), (ROUNDS, 1300, 400), (MED, 1600, 600), (SHELLS, 1600, 40)):
    m.add(typ, px, py)
m.write('MAP02')

# ----- MAP04: cmentarz -----
BELL = 15008
m = Map()
m.area(0, 0, 2048, 1536, 'grave', 128)
for gx in range(256, 1900, 208):                 # rzędy nagrobków, środkowa aleja wolna
    for gy in (176, 336, 496, 1008, 1168, 1328):
        m.block(gx, gy, gx+56, gy+20, 36 + (gx*7+gy) % 3*10, 'PMSTONE', on='grave', light=128)
for gx, gy in ((448, 640), (448, 848), (1056, 640), (1056, 848), (1664, 640), (1664, 848)):   # filary alei
    m.block(gx, gy, gx+48, gy+48, 120, 'PMSTONE', on='grave', light=128)
for x1, y1, x2, y2 in ((880, 1056, 1040, 1232), (1500, 180, 1660, 320)):                      # grobowce
    m.block(x1, y1, x2, y2, 240, 'PMBRICK', on='grave', light=128)
m.door_y(1536, 544, 608); m.area(384, 1616, 768, 1936, 'room', 144)
m.door_y(-80, 1056, 1120); m.area(896, -400, 1280, -80, 'room', 144)
m.door_y(1536, 1568, 1632); m.area(1408, 1616, 1792, 1936, 'room', 144)
m.door_x(2048, 736, 800, kind='gate'); m.area(2128, 560, 2576, 976, 'room', 96); m.exit_x = 2576
m.add(1, 96, 768, 0)
for x, y in ((576, 1824), (1088, -288), (1600, 1824)): m.add(BELL, x, y)
for typ, x, y, sk in ((PASS, 700, 768, None), (CULT, 920, 420, None), (PASS, 720, 1100, None), (CULT, 560, 260, NORMAL),
                      (CULT, 1300, 700, None), (PASS, 1300, 900, None), (CULT, 1400, 260, None), (PASS, 1180, 1420, None),
                      (CULT, 1800, 420, None), (CULT, 1800, 1100, None), (PASS, 1900, 700, NORMAL), (PASS, 1900, 860, None),
                      (CULT, 440, 1430, HARD), (CULT, 1000, 100, None), (BOSS, 2350, 768, None),
                      (CULT, 460, 1700, None), (PASS, 1200, -200, None), (CULT, 1700, 1700, None)):
    m.add(typ, x, y, 180, sk or (1, 2, 3, 4, 5))
for typ, x, y in ((MED, 96, 96), (SHELLS, 96, 1440), (ROUNDS, 800, 768), (MED, 1000, 1470), (SHELLS, 1360, 80),
                  (ROUNDS, 1960, 96), (MED, 1960, 1440), (SHELLS, 1500, 768), (ROUNDS, 420, 1900), (MED, 730, 1900),
                  (SHELLS, 930, -360), (MED, 1240, -360), (ROUNDS, 1450, 1900), (MED, 1750, 1900), (MED, 2180, 610), (SHELLS, 2180, 920)):
    m.add(typ, x, y)
m.write('MAP04')

m = Map(); m.area(0, 0, 256, 256, 'room', 64); m.add(1, 128, 128, 0); m.write('MAP03')
