# Mapy z prostokątów: późniejszy prostokąt nadpisuje wcześniejszy.
KINDS = {  # podłoga, sufit, ściana, flat podłogi, flat sufitu
    'car':   (0, 88, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'room':  (0, 104, 'PMWOOD', 'PMFLOOR', 'PMCEIL'),
    'ward':  (0, 112, 'PMTILE', 'PMTFLOOR', 'PMCEIL'),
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
        if kind in ('room', 'ward'): light = max(light, 140)
        if floor is not None:      # przesunięcie całego sektora w pionie
            c = floor + (c - f) if ceil is None else ceil; f = floor
        elif ceil is not None: c = ceil
        self.sectors.append(dict(floor=f, ceil=c, light=light, kind=kind, wall=wall or w, ff=ff, cf=cf, side=None,
                                 tag=tag or (7 if kind == 'gate' else 0), secret=secret, lock=lock))
        self.rects.append((x1, y1, x2, y2, len(self.sectors)-1))
    def block(self, x1, y1, x2, y2, height, tex, on='car', light=150):
        f, c, w, ff, cf = KINDS[on]
        self.sectors.append(dict(floor=height, ceil=c, light=light, kind=on, wall=w, ff='PMCRATET' if tex == 'PMCRATE' else 'PMFLOOR', cf=cf, side=tex,
                                 tag=0, secret=False, lock=1, org=(x1, y1, x2, y2)))
        self.rects.append((x1, y1, x2, y2, len(self.sectors)-1))
    def _outside(self, a, b, fa, fb):
        # po której stronie 80-jednostkowego przejścia leży istniejące pomieszczenie (ściana, w której siedzą drzwi)
        def solid(p):
            s = self.sector_at(*p); return bool(s) and s['kind'] not in DOORS
        return solid(fa) and not solid(fb), solid(fb) and not solid(fa)
    def door_x(self, x, y1, y2, kind='door', light=128, floor=0, wall=None, tag=0, lock=1):   # przejście w poziomie, 80 jednostek
        k = dict(light=light, floor=floor, wall=wall)
        if kind == 'secret':       # sekret: drzwi równo z powierzchnią ściany, bez wnęki
            ym = (y1+y2)//2; lo, hi = self._outside(0, 0, (x-8, ym), (x+88, ym))
            if hi:
                self.area(x+64, y1, x+80, y2, kind, ceil=floor, tag=tag, lock=lock, **k); self.area(x, y1, x+64, y2, 'link', ceil=floor+80, **k)
            else:
                self.area(x, y1, x+16, y2, kind, ceil=floor, tag=tag, lock=lock, **k); self.area(x+16, y1, x+80, y2, 'link', ceil=floor+80, **k)
            return
        self.area(x, y1, x+32, y2, 'link', ceil=floor+80, **k); self.area(x+32, y1, x+48, y2, kind, ceil=floor, tag=tag, lock=lock, **k)
        self.area(x+48, y1, x+80, y2, 'link', ceil=floor+80, **k)
    def door_y(self, y, x1, x2, kind='door', light=128, floor=0, wall=None, tag=0, lock=1):   # przejście w pionie
        k = dict(light=light, floor=floor, wall=wall)
        if kind == 'secret':
            xm = (x1+x2)//2; lo, hi = self._outside(0, 0, (xm, y-8), (xm, y+88))
            if hi:
                self.area(x1, y+64, x2, y+80, kind, ceil=floor, tag=tag, lock=lock, **k); self.area(x1, y, x2, y+64, 'link', ceil=floor+80, **k)
            else:
                self.area(x1, y, x2, y+16, kind, ceil=floor, tag=tag, lock=lock, **k); self.area(x1, y+16, x2, y+80, 'link', ceil=floor+80, **k)
            return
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

    def clear_report(self, name):
        """Ostrzega o przedmiotach, do których gracz (promień 16) nie dojdzie: przejście węższe niż 32 jednostki."""
        G = 8; R = 2
        start = next(t for t in self.things if t[2] == 1); cache = {}
        def cell(i, j):
            if (i, j) not in cache:
                s = self.sector_at(i*G+3.3, j*G+3.3)
                if s is None: v = None
                elif s['kind'] in DOORS and s['side'] is None: v = (s['floor'], s['floor']+80)
                else: v = (s['floor'], s['ceil'])
                cache[(i, j)] = v
            return cache[(i, j)]
        def free(i, j, f):
            for di in range(-R, R+1):
                for dj in range(-R, R+1):
                    if di*di+dj*dj > R*R+1: continue
                    v = cell(i+di, j+dj)
                    if not v or abs(v[0]-f) > 24 or v[1]-v[0] < 56: return False
            return True
        i0, j0 = start[0]//G, start[1]//G; seen = {(i0, j0)}; todo = [(i0, j0)]
        while todo:
            i, j = todo.pop(); f = cell(i, j)[0]
            for n in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
                if n in seen: continue
                v = cell(*n)
                if v and abs(v[0]-f) <= 24 and free(n[0], n[1], v[0]): seen.add(n); todo.append(n)
        bad = [(t[2], t[0], t[1]) for t in self.things if t[2] not in (1, 15012, 15013) and (t[0]//G, t[1]//G) not in seen]
        if bad: print('UWAGA nieosiagalne dla gracza', name, bad[:12])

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
        import json, os
        for d in list(R):      # skrzynia / ławka tuż przed drzwiami zastawia wejście: takie bloki usuwamy
            if S[d[4]]['kind'] not in DOORS or S[d[4]]['side'] is not None: continue
            hz = (d[2] - d[0]) > (d[3] - d[1])       # drzwi w poziomie (ściana wzdłuż x), przejście wzdłuż y
            for b in list(R):
                sb = S[b[4]]
                if not (sb['side'] and sb['floor'] > 24): continue
                lat = (b[0] < d[2] + 48 and b[2] > d[0] - 48) if hz else (b[1] < d[3] + 48 and b[3] > d[1] - 48)
                fr = (b[1] < d[3] + 80 and b[3] > d[1] - 80) if hz else (b[0] < d[2] + 80 and b[2] > d[0] - 80)
                if lat and fr:
                    print('blok przy drzwiach usuniety', name, d[:4], b[:4], sb['side']); R.remove(b)
        BIG = {2, 5, 6, 8, 13, 14, 15, 17, 18}
        blocks = [b for b in R if S[b[4]]['side'] and S[b[4]]['floor'] > 24]
        def free(x, y, rad):
            if any(b[0] - rad < x < b[2] + rad and b[1] - rad < y < b[3] + rad for b in blocks): return False
            return all(self.sector_at(x + dx, y + dy) is not None for dx in (-rad, rad) for dy in (-rad, rad))
        for i, t in enumerate(self.things):      # punkty zasadzek: wróg musi się zmieścić (inaczej FireWave go pomija)
            if t[2] != 15012: continue
            rad = (32 if t[5][1] in BIG else 22)
            if free(t[0], t[1], rad): continue
            for d in range(8, 161, 8):
                c = [(t[0] + dx, t[1] + dy) for dx in (-d, 0, d) for dy in (-d, 0, d) if dx or dy]
                ok = [q for q in c if free(q[0], q[1], rad)]
                if ok:
                    print('punkt zasadzki przesuniety', name, (t[0], t[1]), '->', ok[0]); self.things[i] = (ok[0][0], ok[0][1]) + tuple(t[2:]); break
            else: print('UWAGA punkt zasadzki nie miesci sie', name, t[:2])
        sd = []
        for d in R:      # tajne drzwi: punkt stania po stronie jawnej i kierunek patrzenia (do testow CI)
            if S[d[4]]['kind'] != 'secret' or S[d[4]]['side'] is not None: continue
            hz = (d[2] - d[0]) > (d[3] - d[1]); cx, cy = (d[0] + d[2]) // 2, (d[1] + d[3]) // 2
            for sgn in (-1, 1):
                px, py = (cx, cy + sgn * 40) if hz else (cx + sgn * 40, cy)
                sec = self.sector_at(px, py)
                if sec and sec['kind'] not in DOORS and not sec['secret']:
                    ang = (90 if sgn < 0 else 270) if hz else (0 if sgn < 0 else 180)
                    sd.append([px, py, ang]); break
        ex = [r for r in R if self.exit_x is not None and r[2] == self.exit_x]
        try: D = json.load(open('tmp_mapdata.json'))
        except Exception: D = {}
        D[name] = dict(things=[list(t[:5]) + [list(t[5])] for t in self.things], sdoors=sd, ssec=[[(r[0]+r[2])//2, (r[1]+r[3])//2] for r in R if S[r[4]]['secret']], nsec=sum(1 for q in S if q['secret']), exit=[self.exit_x - 48, (ex[0][1] + ex[0][3]) // 2] if ex else None)
        json.dump(D, open('tmp_mapdata.json', 'w'))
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
                    if special_tex and special_tex.startswith('PMEXIT'): L.update(special=243, playeruse=True, playerpush=True)
                if isdoor(right): L['dontpegbottom'] = True
                sides.append(side); L.update(sidefront=len(sides)-1, blocking=True)
            else:
                a, b = S[right], S[left]
                low = a if a['floor'] > b['floor'] else b
                lower = low['side'] or low['wall']
                if lower == 'PMPERON' and low.get('org'):    # malowidło: wzór zaczyna się na brzegu płyty, nie od współrzędnej świata
                    hz = p1[1] == p2[1]; ax = 0 if hz else 1; o = low['org']
                    inc = p2[ax] > p1[ax]; st = o[ax] if inc else o[ax+2]
                    off = abs(p1[ax] - st)
                top = a if a['ceil'] < b['ceil'] else b
                other = b if top is a else a
                upper = other['wall']
                if isdoor(left):
                    upper = {'gate': 'PMBARS', 'bars': 'PMBARS', 'lock': 'PMLOCK', 'crack': 'PMCRACK',
                             'secret': S[right]['wall']}.get(S[left]['kind'], 'PMDOOR')
                for s in (right, left):
                    sides.append(dict(sector=s, texturetop=upper, texturebottom=lower, offsetx=0 if (isdoor(left) and S[left]['kind'] != 'secret') else off))
                L.update(sidefront=len(sides)-2, sideback=len(sides)-1, twosided=True)
                if isdoor(left) and S[left]['kind'] in ('door', 'lock', 'secret'):
                    kind = S[left]['kind']; locked = kind == 'lock'
                    if kind == 'secret':
                        L.update(special=12, arg0=0, arg1=24, arg2=200, arg3=0, playeruse=True, playerpush=True, repeatspecial=True)
                    else:     # drzwi rozsuwane na boki (Door_Animated), z kluczem dla 'lock'
                        L.update(special=14, arg0=0, arg1=3, arg2=170, arg3=S[left]['lock'] if locked else 0,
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
                    eh = S[r_]['ceil'] - S[r_]['floor']; 
                    if eh not in EXIT_DONE: make_exit(eh, f'PMEXIT{eh}'); EXIT_DONE.add(eh)
                    cuts = [((a0+a1)//2-32, 64, 'PMEXIT' if eh == 88 else f'PMEXIT{eh}')]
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
        def okpt(x, y):
            hits = [self.sector_at(x+dx+.1, y+dy+.1) for dx in (-18, 0, 18) for dy in (-18, 0, 18)]
            return all(h and hits[4] and h['floor'] == hits[4]['floor'] and h['ceil']-h['floor'] >= 56 for h in hits)
        fixed = []
        for i, (x, y, typ, ang, skills, args) in enumerate(self.things):
            if typ == 15015 or okpt(x, y): continue
            for r in range(8, 72, 8):
                cand = [(x+dx, y+dy) for dx in (-r, 0, r) for dy in (-r, 0, r) if (dx or dy)]
                good = [c for c in cand if okpt(*c)]
                if good:
                    self.things[i] = (good[0][0], good[0][1], typ, ang, skills, args); break
        for x, y, typ, ang, skills, args in self.things:
            # przedmiot lub wróg musi stać na równej, wolnej podłodze
            hits = [self.sector_at(x+dx+.1, y+dy+.1) for dx in (-18, 0, 18) for dy in (-18, 0, 18)]
            if typ != 15015 and not all(h and h['floor'] == hits[4]['floor'] and h['ceil']-h['floor'] >= 56 for h in hits): BAD.append((typ, x, y))
            d = dict(x=float(x), y=float(y), type=typ, angle=ang, single=True, coop=True, dm=True)
            for k in skills: d[f'skill{k}'] = True
            for i, a in enumerate(args): d[f'arg{i}'] = a
            t += thing_block('thing', d)
        assert not BAD, (name, 'zle punkty', BAD)
        self.clear_report(name)
        lumps = [(name, b''), ('TEXTMAP', t.encode()), ('ENDMAP', b'')]
        body = b''; dirb = b''
        for n, data in lumps:
            dirb += struct.pack('<ii8s', 12+len(body), len(data), n.encode()); body += data
        open(f'pk3/maps/{name}.wad', 'wb').write(struct.pack('<4sii', b'PWAD', len(lumps), 12+len(body))+body+dirb)
        print(name, len(used), 'sektorow', len(lines), 'linii', len(self.things), 'obiektow')

CULT, MED, ROUNDS, SHELLS, PASS, BOSS, REV, KEY = 15000, 15001, 15002, 15003, 15004, 15005, 15006, 15007
NORMAL, HARD = (2, 3, 4, 5), (4, 5)

exec(open('map_wspolne.py', encoding='utf-8').read())
exec(open('map_wagony.py', encoding='utf-8').read())
exec(open('map_stacja.py', encoding='utf-8').read())
exec(open('map_cmentarz.py', encoding='utf-8').read())
exec(open('map_dom.py', encoding='utf-8').read())
exec(open('map_mokradla.py', encoding='utf-8').read())
exec(open('map_rynek.py', encoding='utf-8').read())
exec(open('map_szpital.py', encoding='utf-8').read())
exec(open('map_katakumby.py', encoding='utf-8').read())
exec(open('map_katedra.py', encoding='utf-8').read())
exec(open('map_msza.py', encoding='utf-8').read())

m = Map(); m.area(0, 0, 256, 256, 'room', 64); m.add(1, 128, 128, 0); m.write('MAP03')
