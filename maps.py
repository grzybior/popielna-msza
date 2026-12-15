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
    'yard':  (0, 320, 'PMBRICK', 'PMDIRT', 'F_SKY1'),
    'chapel':(0, 144, 'PMBRICK', 'PMCOBBLE', 'PMCEIL'),
    'crypt': (-96, 24, 'PMCRYPT', 'PMCOBBLE', 'PMCEIL'),
    'secret':(0, 0, 'PMBRICK', 'PMCOBBLE', 'PMCEIL'),
    'bars':  (0, 0, 'PMBRICK', 'PMCOBBLE', 'PMCEIL'),
    'crack': (0, 0, 'PMBRICK', 'PMCOBBLE', 'PMCEIL'),
}
DOORS = ('door', 'lock', 'gate', 'secret', 'bars', 'crack')
def thing_block(name, d):
    f = lambda v: ('true' if v else 'false') if isinstance(v, bool) else (f'"{v}"' if isinstance(v, str) else str(v))
    return name + '{' + ''.join(f'{k}={f(v)};' for k, v in d.items()) + '}\n'

class Map:
    def __init__(self): self.sectors = []; self.rects = []; self.things = []; self.exit_x = None
    def area(self, x1, y1, x2, y2, kind, light=160, wall=None, floor=None, ceil=None, tag=0, secret=False, lock=1):
        f, c, w, ff, cf = KINDS[kind]
        if floor is not None:      # przesunięcie całego sektora w pionie
            c = floor + (c - f) if ceil is None else ceil; f = floor
        elif ceil is not None: c = ceil
        self.sectors.append(dict(floor=f, ceil=c, light=light, kind=kind, wall=wall or w, ff=ff, cf=cf, side=None,
                                 tag=tag or (7 if kind == 'gate' else 0), secret=secret, lock=lock))
        self.rects.append((x1, y1, x2, y2, len(self.sectors)-1))
    def block(self, x1, y1, x2, y2, height, tex, on='car', light=150):
        f, c, w, ff, cf = KINDS[on]
        self.sectors.append(dict(floor=height, ceil=c, light=light, kind=on, wall=w, ff='PMFLOOR', cf=cf, side=tex,
                                 tag=0, secret=False, lock=1))
        self.rects.append((x1, y1, x2, y2, len(self.sectors)-1))
    def door_x(self, x, y1, y2, kind='door', light=128, floor=0, wall=None, tag=0, lock=1):   # przejście w poziomie, 80 jednostek
        k = dict(light=light, floor=floor, wall=wall)
        self.area(x, y1, x+32, y2, 'link', ceil=floor+80, **k); self.area(x+32, y1, x+48, y2, kind, ceil=floor, tag=tag, lock=lock, **k)
        self.area(x+48, y1, x+80, y2, 'link', ceil=floor+80, **k)
    def door_y(self, y, x1, x2, kind='door', light=128, floor=0, wall=None, tag=0, lock=1):   # przejście w pionie
        k = dict(light=light, floor=floor, wall=wall)
        self.area(x1, y, x2, y+32, 'link', ceil=floor+80, **k); self.area(x1, y+32, x2, y+48, kind, ceil=floor, tag=tag, lock=lock, **k)
        self.area(x1, y+48, x2, y+80, 'link', ceil=floor+80, **k)
    def stairs_x(self, x, y1, y2, f0, f1, ceil, kind='yard', light=128, step=32, wall=None):   # schody rosnące/malejące w stronę +x
        n = abs(f1-f0)//16
        for i in range(n):
            f = f0 + (i+1)*16*(1 if f1 > f0 else -1)
            self.area(x+i*step, y1, x+(i+1)*step, y2, kind, light, wall, floor=f, ceil=ceil)
    def stairs_y(self, y, x1, x2, f0, f1, ceil, kind='yard', light=128, step=32, wall=None):
        n = abs(f1-f0)//16
        for i in range(n):
            f = f0 + (i+1)*16*(1 if f1 > f0 else -1)
            self.area(x1, y+i*step, x2, y+(i+1)*step, kind, light, wall, floor=f, ceil=ceil)
    def add(self, typ, x, y, angle=180, skills=(1, 2, 3, 4, 5), args=()): self.things.append((x, y, typ, angle, skills, args))

    def sector_at(self, x, y):
        hit = None
        for r in self.rects:
            if r[0] < x < r[2] and r[1] < y < r[3]: hit = self.sectors[r[4]]
        return hit

    def check_reach(self, name, keys=()):
        """Zalewanie siatki od startu: drzwi otwarte, o ile mamy klucz; schody do 24 jednostek."""
        G = 16
        start = next(t for t in self.things if t[2] == 1)
        cache = {}
        def cell(i, j):
            if (i, j) not in cache:
                s = self.sector_at(i*G+8, j*G+8)
                if s is None: v = None
                elif s['kind'] in DOORS and s['side'] is None:
                    closed = (s['kind'] == 'lock' and s['lock'] not in keys) or (s['kind'] in ('bars', 'gate', 'crack') and 'open' not in keys)
                    v = None if closed else (s['floor'], s['floor']+80)
                else: v = (s['floor'], s['ceil'])
                cache[(i, j)] = v
            return cache[(i, j)]
        todo = [(start[0]//G, start[1]//G)]; seen = set(todo)
        while todo:
            i, j = todo.pop(); f, c = cell(i, j)
            for n in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                v = cell(*n)
                if n not in seen and v and v[0]-f <= 24 and min(c, v[1])-max(f, v[0]) >= 56:
                    seen.add(n); todo.append(n)
        return lambda x, y: (int(x)//G, int(y)//G) in seen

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
        def isdoor(s): return S[s]['kind'] in DOORS and S[s]['side'] is None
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
                if isdoor(left):
                    upper = {'gate': 'PMBARS', 'bars': 'PMBARS', 'lock': 'PMLOCK', 'crack': 'PMCRACK',
                             'secret': S[right]['wall']}.get(S[left]['kind'], 'PMDOOR')
                for s in (right, left):
                    sides.append(dict(sector=s, texturetop=upper, texturebottom=lower, offsetx=0 if isdoor(left) else off))
                L.update(sidefront=len(sides)-2, sideback=len(sides)-1, twosided=True)
                if isdoor(left) and S[left]['kind'] in ('door', 'lock', 'secret'):
                    kind = S[left]['kind']; locked = kind == 'lock'
                    L.update(special=13 if locked else 12, arg0=0, arg1=24, arg2=200, arg3=S[left]['lock'] if locked else 0,
                             playeruse=True, playerpush=True, repeatspecial=True)
                    if kind == 'door': L.update(monsteruse=True)
                    if kind == 'secret': L.update(secret=True)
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
        for s in sides: s['sector'] = remap[s['sector']]
        t = 'namespace="zdoom";\n'
        for p in verts: t += thing_block('vertex', dict(x=float(p[0]), y=float(p[1])))
        for old in sorted(used):
            s = S[old]
            d = dict(heightfloor=s['floor'], heightceiling=s['ceil'],
                     texturefloor=(s['side'] if s['side'] else s['ff']), textureceiling=s['cf'], lightlevel=s['light'])
            if s['tag'] and s['side'] is None: d['id'] = s['tag']
            if s['secret']: d['special'] = 1024
            t += thing_block('sector', d)
        for s in sides: t += thing_block('sidedef', s)
        for L in lines: t += thing_block('linedef', L)
        BAD = []
        for x, y, typ, ang, skills, args in self.things:
            # przedmiot lub wróg musi stać na równej, wolnej podłodze
            hits = [self.sector_at(x+dx+.1, y+dy+.1) for dx in (-18, 0, 18) for dy in (-18, 0, 18)]
            if typ != 15015 and not all(h and h['floor'] == hits[4]['floor'] and h['ceil']-h['floor'] >= 56 for h in hits): BAD.append((typ, x, y))
            d = dict(x=float(x), y=float(y), type=typ, angle=ang, single=True, coop=True, dm=True)
            for k in skills: d[f'skill{k}'] = True
            for i, a in enumerate(args): d[f'arg{i}'] = a
            t += thing_block('thing', d)
        assert not BAD, (name, 'zle punkty', BAD)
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

exec(open('map_cmentarz.py').read())

m = Map(); m.area(0, 0, 256, 256, 'room', 64); m.add(1, 128, 128, 0); m.write('MAP03')
