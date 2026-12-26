import os, struct, wave, random, math, zipfile, shutil
import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin
random.seed(7); rng = np.random.default_rng(7)
shutil.rmtree('pk3', ignore_errors=True)
for d in ['maps','sprites','textures','flats','sounds','graphics','hires']: os.makedirs('pk3/'+d)
for f in os.listdir('src'): shutil.copy('src/'+f, 'pk3/'+f)

def png(path, im, off=None):
    info = PngImagePlugin.PngInfo()
    if off: info.add(b'grAb', struct.pack('>ii', *off))
    im.save(path, pnginfo=info)

# ---------- cieniowanie: płaskie kształty dostają objętość, ziarno i obrys ----------
def shade(im, strength=1.0, outline=True):
    a = np.array(im.convert('RGBA')).astype(float)
    solid = a[..., 3] > 0
    key = (a[..., 0]*65536 + a[..., 1]*256 + a[..., 2]).astype(int); key[~solid] = -1
    light = np.ones(key.shape)
    for c in np.unique(key[solid]):
        m = key == c
        d = ndimage.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1]
        r = min(9.0, d.max()) or 1
        h = np.sqrt(np.clip(1 - (1 - np.minimum(d, r)/r)**2, 0, 1)) * r
        gy, gx = np.gradient(h)
        n = np.dstack((-gx, -gy, np.ones_like(h))); n /= np.linalg.norm(n, axis=2, keepdims=True)
        lv = np.array((-.55, -.65, .52)); lv /= np.linalg.norm(lv)
        light[m] = (0.45 + 0.9*np.clip(n @ lv, 0, 1))[m]
    light = 1 + (light - 1)*strength
    grain = 1 + (ndimage.gaussian_filter(rng.standard_normal(key.shape), .7))*0.16
    a[..., :3] *= (light*grain)[..., None]
    if outline:
        edge = solid & ~ndimage.binary_erosion(solid)
        a[edge, :3] *= .35
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')

def canvas(w, h):
    im = Image.new('RGBA', (w, h)); return im, ImageDraw.Draw(im)

# ---------- grafiki od autora (folder art/) ----------
def art(name):
    p = next((q for q in (f'art/{name}{e}' for e in ('.png', '.jpg', '.jpeg')) if os.path.exists(q)), None)
    if not p: return None
    im = Image.open(p).convert('RGBA'); a = np.array(im)
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    a[(r > 170) & (b > 170) & (g < 110), 3] = 0      # magenta -> przezroczystość
    a[a[..., 3] < 24, 3] = 0
    return Image.fromarray(a, 'RGBA')

def extrude(f):
    """Rękaw ucięty prawą krawędzią pola przedłużamy w dół i w prawo, poza ekran."""
    w, h = f.size
    if (np.array(f)[:, w-4, 3] > 128).sum() < h*0.04: return f
    # tylko największy ucięty fragment (rękaw), nie np. koniec drzewca
    lab, count = ndimage.label(np.array(f)[:, w-4, 3] > 128)
    rows = np.where(lab == 1 + np.argmax(np.bincount(lab)[1:]))[0]
    n = int(w*1.1); out = Image.new('RGBA', (w+n, h+n))
    strip = Image.new('RGBA', (6, h)); strip.paste(f.crop((w-8, rows[0], w-2, rows[-1]+1)), (0, int(rows[0])))
    for i in range(0, n, 3): out.alpha_composite(strip, (w-8+i, int(i*0.9)))
    out.alpha_composite(f.crop((0, 0, w-2, h)), (0, 0))
    return out

def cells(im, cols, rows):
    w, h = im.width/cols, im.height/rows
    return [[im.crop((int(x*w), int(y*h), int((x+1)*w), int((y+1)*h))) for x in range(cols)] for y in range(rows)]

textures_lump = []
def hires(kind, name, im, scale, off=(0, 0)):
    """Grafika o wyższej rozdzielczości: im jest `scale` razy większy niż rozmiar w grze."""
    path = f'hires/{name}.png'; im.save('pk3/'+path)
    o = f'    Offset {off[0]}, {off[1]}\n' if kind == 'sprite' else ''
    textures_lump.append(f'{kind} "{name}", {im.width}, {im.height}\n{{\n    XScale {scale}\n    YScale {scale}\n{o}    Patch "{path}", 0, 0\n}}\n')

def fit(im, height):
    im = im.crop(im.getbbox()); k = height/im.height
    return im.resize((max(1, round(im.width*k)), height), Image.LANCZOS)

# ---------- tekstury ----------
def fbm(w, h, scale=16):
    out = np.zeros((h, w)); amp = 1.0
    for s in (scale, scale/2, scale/4, 2):
        small = rng.standard_normal((max(2, int(h/s)), max(2, int(w/s))))
        out += amp*ndimage.zoom(small, (h/small.shape[0], w/small.shape[1]), order=3, mode='grid-wrap')[:h, :w]
        amp *= .6
    return out
def surf(w, h, base, var=10, scale=16):
    n = fbm(w, h, scale)
    return Image.fromarray(np.clip(np.array(base)+n[..., None]*var, 0, 255).astype(np.uint8), 'RGB')
def bevel(d, box, light=(150, 110, 70), dark=(20, 10, 6), width=2):
    x0, y0, x1, y1 = box
    for i in range(width):
        d.line((x0+i, y1-i, x0+i, y0+i, x1-i, y0+i), fill=light)
        d.line((x0+i, y1-i, x1-i, y1-i, x1-i, y0+i), fill=dark)
def wood(w, h):
    im = surf(w, h*4, (84, 48, 28), 9, 8).resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    for x in range(0, w, 64):
        bevel(d, (x+6, 8, x+57, h-58), (44, 22, 12), (140, 96, 58))
        bevel(d, (x+6, h-44, x+57, h-8), (44, 22, 12), (140, 96, 58))
        d.line((x, 0, x, h), fill=(28, 14, 8), width=2)
    d.rectangle((0, h-54, w, h-49), fill=(150, 112, 50)); d.line((0, h-54, w, h-54), fill=(225, 190, 110))
    return im
def brick(w, h):
    im = surf(w, h, (104, 50, 40), 14, 8); d = ImageDraw.Draw(im)
    for r in range(h//16):
        for c in range(-1, w//32+1):
            x = c*32 + (r % 2)*16
            d.rectangle((x, r*16, x+31, r*16+15), outline=(52, 40, 36))
            d.line((x+1, r*16+1, x+30, r*16+1), fill=(140, 82, 64))
    return im
TEX = {}
def texture(name, im, w, h, artname):
    a = art(artname)
    if a: hires('texture', name, a.resize((w*4, h*4), Image.LANCZOS), 4)
    else: png(f'pk3/textures/{name}.png', im.resize((w, h), Image.LANCZOS) if im.size != (w, h) else im)
    TEX[name] = im
def flat(name, im, artname):
    a = art(artname)
    if a: hires('flat', name, a.resize((256, 256), Image.LANCZOS), 4)
    else: png(f'pk3/flats/{name}.png', im)

texture('PMPERON', TEX_BRICK_FALLBACK if False else Image.new('RGB', (640, 200), (60, 40, 40)), 640, 200, 'tex_peron')
texture('PMWOOD', wood(128, 128).crop((0, 40, 128, 128)), 128, 88, 'tex_drewno')
win = wood(128, 128).crop((0, 40, 128, 128)); d = ImageDraw.Draw(win)
d.rectangle((28, 12, 100, 54), fill=(16, 22, 38))
for i in range(30): d.point((random.randint(30, 98), random.randint(14, 36)), fill=(120, 130, 150))
d.ellipse((76, 18, 88, 30), fill=(210, 190, 170))
for x in range(30, 100, 6):
    hh = random.randint(6, 16); d.polygon([(x-4, 52), (x, 52-hh), (x+4, 52)], fill=(6, 8, 12))
bevel(d, (26, 10, 102, 56), (200, 160, 80), (60, 40, 14), 4); d.line((64, 12, 64, 54), fill=(150, 112, 50), width=3)
wood_art = art('tex_drewno')
if wood_art and not art('tex_okno'):
    win = wood_art.resize((512, 352), Image.LANCZOS); d = ImageDraw.Draw(win)
    d.rectangle((112, 48, 400, 216), fill=(14, 20, 36, 255))
    for i in range(90): d.point((random.randint(120, 392), random.randint(56, 140)), fill=(150, 160, 180))
    d.ellipse((300, 70, 348, 118), fill=(196, 92, 72, 255))
    for x in range(116, 396, 20):
        hh = random.randint(24, 70); d.polygon([(x-16, 214), (x, 214-hh), (x+16, 214)], fill=(5, 7, 10, 255))
    bevel(d, (104, 40, 408, 224), (214, 172, 90), (58, 38, 12), 16); d.line((256, 48, 256, 216), fill=(146, 108, 46), width=10)
    hires('texture', 'PMWIND', win.crop((96, 0, 416, 352)), 4)
else:
    own = art('tex_okno')
    if own: hires('texture', 'PMWIND', own.resize((512, 352), Image.LANCZOS).crop((96, 0, 416, 352)), 4)
    else: png('pk3/textures/PMWIND.png', win.crop((24, 0, 104, 88)))
door = surf(64, 80, (66, 72, 72), 7, 12); d = ImageDraw.Draw(door)
bevel(d, (0, 0, 63, 79), (130, 136, 132), (16, 18, 18), 3)
bevel(d, (10, 8, 53, 36), (20, 22, 22), (120, 126, 122)); d.rectangle((14, 12, 49, 32), fill=(18, 24, 36))
bevel(d, (10, 56, 53, 72), (20, 22, 22), (120, 126, 122))
d.rectangle((46, 44, 55, 48), fill=(196, 160, 70)); d.ellipse((52, 43, 58, 49), fill=(225, 195, 100))
for y in range(6, 78, 12):
    for x in (5, 58): d.point((x, y), fill=(190, 190, 180)); d.point((x+1, y+1), fill=(10, 10, 10))
texture('PMDOOR', door, 64, 80, 'tex_drzwi')
lock = door.copy(); d = ImageDraw.Draw(lock)
d.rectangle((22, 40, 40, 56), fill=(120, 20, 16)); d.ellipse((28, 43, 34, 49), fill=(10, 0, 0)); d.line((31, 48, 31, 53), fill=(10, 0, 0), width=2)
texture('PMLOCK', lock, 64, 80, 'tex_drzwi_zamek')
# drzwi rozsuwane na boki (Door_Animated): klatki, w których dwie połówki odsuwają się od środka
def door_frames(name, n=8):
    hp = f'pk3/hires/{name}.png'
    if os.path.exists(hp): src = Image.open(hp).convert('RGBA'); sc = 4
    else: src = Image.open(f'pk3/textures/{name}.png').convert('RGBA'); sc = 1
    w, h = src.size; half = w // 2; names = [name]
    for k in range(1, n + 1):
        sh = int(half * k / n * 1.02); fr = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        fr.alpha_composite(src.crop((0, 0, half, h)), (-sh, 0)); fr.alpha_composite(src.crop((half, 0, w, h)), (half + sh, 0))
        # cień w szczelinie, żeby drzwi nie wyglądały na wyciętą kartkę
        nm = f'{name}{k}'; hires('texture', nm, fr, sc); names.append(nm)
    return names
anim = ''
for nm in ('PMDOOR', 'PMLOCK'):
    fr = door_frames(nm)
    anim += f'animateddoor {nm} opensound PMDoorOpen closesound PMDoorClose ' + ' '.join(f'pic {p}' for p in fr) + '\n'
open('pk3/animdefs.txt', 'w').write(anim)
open('pk3/sndseq.txt', 'w').write(':PMDoorOpen\n    play doors/dr1_open\n    nostopcutoff\n    end\n:PMDoorClose\n    play doors/dr1_close\n    nostopcutoff\n    end\n')
sw = surf(64, 88, (44, 36, 30), 6); d = ImageDraw.Draw(sw)
bevel(d, (4, 20, 59, 87), (110, 86, 60), (20, 14, 10), 3)
for x in range(8, 58, 10): d.line((x, 24, x, 86), fill=(58, 40, 28), width=1); d.line((x+1, 24, x+1, 86), fill=(120, 92, 62))
for y in (36, 70): d.rectangle((5, y, 58, y+6), fill=(46, 46, 50)); [d.ellipse((x, y+2, x+2, y+4), fill=(150, 150, 150)) for x in range(8, 58, 12)]
d.ellipse((46, 52, 54, 60), outline=(190, 170, 90), width=2)
d.rectangle((6, 2, 57, 17), fill=(10, 24, 14)); d.rectangle((6, 2, 57, 17), outline=(120, 120, 110), width=2)
try:
    from PIL import ImageFont
    fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 11)
    d.text((32, 10), 'WYJŚCIE', font=fnt, fill=(120, 255, 130), anchor='mm')
except Exception:
    d.rectangle((14, 7, 50, 12), fill=(120, 255, 130))
ex_art = art('tex_wyjscie')
def make_exit(h, name):
    ah = min(h, 112)      # wysokość samej bramy; wyższe ściany dostają ciemne tło nad nią
    if ex_art:      # brama z grafiki + podświetlany napis rysowany tutaj (generator obrazów kaleczy polskie litery)
        from PIL import ImageFont, ImageFilter
        W4, H4 = 256, ah * 4
        g = ex_art.resize((W4, H4), Image.LANCZOS).convert('RGBA'); pn = Image.new('RGBA', g.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(pn)
        s_ = H4 / 352
        pd.rectangle((10, int(8*s_), 245, int(74*s_)), fill=(6, 22, 12, 255), outline=(150, 156, 148, 255), width=6)
        f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(44*min(1, s_*1.15)))
        gl = Image.new('RGBA', g.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).text((128, int(41*s_)), 'WYJŚCIE', font=f2, fill=(90, 255, 130, 255), anchor='mm')
        pn = Image.alpha_composite(pn, gl.filter(ImageFilter.GaussianBlur(5))); pn = Image.alpha_composite(pn, gl)
        g.alpha_composite(pn)
        big = Image.new('RGBA', (256, h * 4), (34, 26, 22, 255)); big.alpha_composite(g, (0, h * 4 - H4))
        hires('texture', name, big, 4)
    else:
        png(f'pk3/textures/{name}.png', sw if h == 88 else sw.resize((64, h)))
EXIT_DONE = set()
for _h in (88, 104, 112, 120, 144, 200, 240, 320): make_exit(_h, 'PMEXIT' if _h == 88 else f'PMEXIT{_h}'); EXIT_DONE.add(_h)
texture('PMBRICK', brick(128, 128), 128, 128, 'tex_cegla')
seat = surf(64, 64, (100, 24, 24), 8, 6); d = ImageDraw.Draw(seat)
for y in range(8, 64, 16):
    for x in range(8, 64, 16):
        d.point((x, y), fill=(40, 6, 6)); d.point((x-1, y-1), fill=(170, 70, 56))
for x in range(0, 64, 16): d.line((x, 0, x, 63), fill=(70, 14, 14))
texture('PMSEAT', seat, 64, 64, 'tex_siedzenie')
crate = surf(64, 64, (96, 70, 44), 12, 6); d = ImageDraw.Draw(crate)
for x in range(0, 64, 16): d.line((x, 0, x, 63), fill=(34, 22, 12), width=2); d.line((x+2, 0, x+2, 63), fill=(128, 98, 62))
for i in range(40): x = random.randint(0, 63); y = random.randint(0, 55); d.line((x, y, x, y+random.randint(3, 8)), fill=(70, 48, 28))
bevel(d, (0, 0, 63, 63), (150, 116, 72), (26, 16, 8), 4)
d.line((5, 58, 58, 5), fill=(58, 38, 20), width=7); d.line((5, 56, 56, 5), fill=(120, 90, 56), width=2)
d.rectangle((16, 26, 47, 38), fill=(190, 178, 150)); d.line((19, 30, 44, 30), fill=(40, 30, 20)); d.line((19, 34, 38, 34), fill=(40, 30, 20))
for x, y in ((7, 7), (56, 7), (7, 56), (56, 56)): d.ellipse((x-1, y-1, x+1, y+1), fill=(170, 170, 165))
texture('PMCRATE', crate, 64, 64, 'tex_skrzynia')
ct = surf(64, 64, (84, 62, 38), 12, 6); d = ImageDraw.Draw(ct)
for y in range(0, 64, 16): d.line((0, y, 63, y), fill=(30, 20, 10), width=2)
bevel(d, (0, 0, 63, 63), (130, 100, 64), (28, 18, 10), 3)
flat('PMCRATET', ct, 'tex_skrzynia_gora')
floor = surf(64, 64, (70, 50, 36), 9, 6); d = ImageDraw.Draw(floor)
for y in range(0, 64, 16):
    d.line((0, y, 63, y), fill=(30, 20, 14)); x = random.randint(8, 56); d.line((x, y, x, y+15), fill=(30, 20, 14))
flat('PMFLOOR', floor, 'tex_podloga')
ceil = surf(64, 64, (96, 88, 72), 6, 12); d = ImageDraw.Draw(ceil)
bevel(d, (0, 0, 63, 63), (140, 130, 108), (40, 36, 30), 2)
for x in (6, 57):
    for y in (6, 32, 57): d.ellipse((x-1, y-1, x+1, y+1), fill=(170, 160, 130))
flat('PMCEIL', ceil, 'tex_sufit')
cob = surf(64, 64, (58, 60, 66), 8, 6); d = ImageDraw.Draw(cob)
for r in range(4):
    for c in range(-1, 5):
        x = c*16 + (r % 2)*8; bevel(d, (x+1, r*16+1, x+14, r*16+14), (104, 108, 118), (20, 20, 24))
flat('PMCOBBLE', cob, 'tex_bruk')
SKIN=(176,128,98,255); DARK=(34,30,34,255); ROBE=(96,22,30,255); STEEL=(140,142,152,255); IRON=(78,76,82,255)
WOOD=(112,72,40,255); CLOTH=(74,66,50,255); BRASS=(176,138,60,255); FIRE=(255,196,60,255); PALE=(190,170,160,255)
dirt = surf(64, 64, (54, 46, 36), 11, 8); d = ImageDraw.Draw(dirt)
for i in range(90):
    x, y = random.randint(0, 63), random.randint(0, 63); d.line((x, y, x+random.randint(-2, 2), y-3), fill=(70, 74, 44))
flat('PMDIRT', dirt, 'tex_ziemia')
stone = surf(64, 64, (98, 98, 104), 12, 10); d = ImageDraw.Draw(stone)
bevel(d, (0, 0, 63, 63), (150, 150, 156), (40, 40, 46), 3); d.rectangle((29, 8, 34, 40), fill=(46, 46, 52)); d.rectangle((18, 17, 45, 22), fill=(46, 46, 52))
texture('PMSTONE', stone, 64, 64, 'tex_nagrobek')
bars = surf(64, 88, (16, 14, 18), 3); d = ImageDraw.Draw(bars)
for x in range(4, 64, 12):
    d.line((x, 6, x, 87), fill=(104, 90, 80), width=4); d.line((x-1, 6, x-1, 87), fill=(150, 130, 110))
    d.polygon([(x-3, 8), (x, 0), (x+3, 8)], fill=(150, 130, 110))
for y in (14, 66): d.rectangle((0, y, 63, y+4), fill=(86, 70, 60))
d.ellipse((24, 32, 40, 48), fill=(170, 160, 140)); d.rectangle((28, 45, 36, 52), fill=(170, 160, 140))
for x in (27, 34): d.ellipse((x, 37, x+4, 42), fill=(12, 8, 8))
texture('PMBARS', bars, 64, 88, 'tex_krata')
cr = surf(128, 128, (66, 62, 60), 10, 8); d = ImageDraw.Draw(cr)
for r in range(4):
    for c in range(-1, 3):
        x = c*64 + (r % 2)*32; bevel(d, (x+1, r*32+1, x+62, r*32+30), (104, 98, 92), (30, 26, 26))
for c in (0, 1):
    for r in (0, 2):
        x, y = c*64 + (r % 2)*32 + 16, r*32 + 6; d.rectangle((x, y, x+32, y+22), fill=(14, 10, 10))
        d.ellipse((x+8, y+4, x+24, y+20), fill=(178, 168, 140))
        for ex in (x+11, x+18): d.ellipse((ex, y+9, ex+3, y+13), fill=(10, 6, 6))
texture('PMCRYPT', cr, 128, 128, 'tex_krypta')
ti = surf(128, 128, (176, 188, 176), 6, 8); d = ImageDraw.Draw(ti)
for r in range(4):
    for c in range(4): bevel(d, (c*32+1, r*32+1, c*32+30, r*32+30), (214, 224, 214), (96, 110, 98))
for x, y, w2, h2 in ((20, 40, 8, 40), (70, 10, 6, 28), (96, 70, 10, 36)): d.rectangle((x, y, x+w2, y+h2), fill=(110, 30, 26))   # zacieki krwi
d.rectangle((0, 100, 127, 108), fill=(54, 96, 84))
texture('PMTILE', ti, 128, 128, 'tex_kafle')
tf = surf(128, 128, (150, 160, 150), 6, 8); d = ImageDraw.Draw(tf)
for r in range(4):
    for c in range(4): d.rectangle((c*32, r*32, c*32+31, r*32+31), fill=(196, 204, 196) if (r+c) % 2 == 0 else (78, 96, 88))
flat('PMTFLOOR', tf, 'tex_podloga_szpital')

crk = brick(128, 128); d = ImageDraw.Draw(crk); pts = [(62, 4), (70, 26), (56, 44), (72, 66), (58, 88), (66, 122)]
d.line(pts, fill=(6, 3, 3), width=6)
for a_, b_ in (((56, 44), (30, 52)), ((72, 66), (100, 58)), ((58, 88), (38, 104)), ((70, 26), (92, 18))): d.line((a_, b_), fill=(6, 3, 3), width=3)
texture('PMCRACK', crk, 128, 128, 'tex_pekniecie')
# dzwon na drewnianej ramie
def bell(broken):
    im, d = canvas(128, 144)
    for x in (10, 108): d.rectangle((x, 12, x+10, 143), fill=WOOD)
    d.rectangle((4, 8, 124, 22), fill=WOOD)
    if not broken:
        d.rectangle((58, 22, 70, 36), fill=IRON); d.pieslice((36, 28, 92, 92), 180, 360, fill=BRASS)
        d.polygon([(36, 60), (92, 60), (104, 112), (24, 112)], fill=BRASS); d.rectangle((22, 108, 106, 118), fill=BRASS); d.ellipse((56, 114, 72, 130), fill=IRON)
    else:
        d.polygon([(30, 143), (38, 108), (88, 100), (104, 143)], fill=BRASS); d.line((60, 104, 70, 143), fill=(10, 8, 6, 255), width=6)
    return shade(im)
own = art('dzwon')
for i, (nm, br) in enumerate((('BELLA0', False), ('BELLB0', True))):
    if own:
        f = fit(cells(own, 2, 1)[0][i], 288 if i == 0 else 180); hires('sprite', nm, f, 4, (f.width//2, f.height-2))
    else: png(f'pk3/sprites/{nm}.png', bell(br).resize((64, 72), Image.LANCZOS), (32, 71))
# niebo
sky = np.zeros((128, 1024, 3))
for y in range(128): sky[y] = np.array((14, 8, 22))*(1-y/128) + np.array((86, 30, 32))*(y/128)
sky += fbm(1024, 128, 48)[..., None]*np.array((14, 8, 10))
sky = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8), 'RGB'); d = ImageDraw.Draw(sky)
d.ellipse((150, 20, 186, 56), fill=(214, 120, 90))
x = 0
while x < 1024:
    w_ = random.randint(16, 44); hh = random.randint(8, 30); d.rectangle((x, 128-hh, x+w_, 128), fill=(8, 6, 10))
    d.polygon([(x, 128-hh), (x+w_//2, 128-hh-random.randint(6, 16)), (x+w_, 128-hh)], fill=(8, 6, 10)); x += w_
for tx in (600, 660):
    d.rectangle((tx, 60, tx+22, 128), fill=(6, 4, 8)); d.polygon([(tx-4, 62), (tx+11, 24), (tx+26, 62)], fill=(6, 4, 8))
png('pk3/textures/PMSKY.png', sky)

# ---------- broń ----------
def weapon_sprite(name, im):
    box = im.getbbox(); c = im.crop(box); png(f'pk3/sprites/{name}.png', c, (-box[0]//1, 32-box[1]))

def feather_hard(f):
    """Płomienie i dym ucięte prostą krawędzią pola (lewa lub górna) zamieniamy na miękkie zanikanie."""
    arr = np.array(f).astype(np.float32); al = arr[..., 3]; ys, xs = np.where(al > 8)
    if len(xs) == 0: return f
    x0, y0, x1 = xs.min(), ys.min(), xs.max()
    R = 300
    row = al[y0, x0:x1+1]; col = al[y0:, x0]
    if (row > 200).sum() > 120 and (row > 200).mean() > .25:           # twarda górna krawędź
        ramp = np.clip((np.arange(al.shape[0]) - y0) / R, 0, 1)[:, None]; al = al * np.where(np.arange(al.shape[0])[:, None] >= y0, ramp, 1)
    if x0 <= 3 and (col > 200).sum() > 120:                              # twarda lewa krawędź
        ramp = np.clip((np.arange(al.shape[1]) - x0) / R, 0, 1)[None, :]; al = al * ramp
    arr[..., 3] = al
    return Image.fromarray(arr.astype(np.uint8), 'RGBA')

def soften_sides(f, frac=0.06):
    """Ramiona sięgające krawędzi pola są ucięte prostą linią - zamieniamy ją na miękkie zanikanie."""
    arr = np.array(f).astype(np.float32); w = arr.shape[1]; R = max(2, int(w*frac))
    ramp = np.ones(w, np.float32); ramp[:R] = np.linspace(0, 1, R); ramp[-R:] = np.linspace(1, 0, R)
    arr[..., 3] *= ramp[None, :]
    return Image.fromarray(arr.astype(np.uint8), 'RGBA')

def weapon(prefix, artname, draw):
    a = art(artname)
    if a:
        fr = [feather_hard(c) for c in cells(a, 4, 1)[0]] if prefix in ('PKAD', 'PKOL') else cells(a, 4, 1)[0]
        fr = [soften_sides(c) for c in fr]; boxes = [f.getbbox() for f in fr]
        bottom = max(bb[3] for bb in boxes); k = 132/(bottom - (boxes[0][1] if prefix in ('PKAD', 'PKOL') else min(bb[1] for bb in boxes)))
        for letter, f in zip('ABCD', fr):
            mid = f.width/2; f = extrude(f); bb = f.getbbox(); f = f.crop(bb)
            f = f.resize((max(1, round(f.width*k*3)), max(1, round(f.height*k*3))), Image.LANCZOS)
            left, top = 188 + (bb[0]-mid)*k, 204 - (bottom-bb[1])*k
            if prefix == 'PFRK' and letter == 'A': rest = (f.copy(), left, top)
            if prefix == 'PFRK' and letter == 'B':      # zamach: widły cofnięte w dół i w prawo
                f, left, top = rest[0], rest[1] + 24, rest[2] + 20
            if prefix == 'PFRK' and letter == 'D':
                f = rest[0].rotate(-13, expand=True, resample=Image.BICUBIC); f = f.crop(f.getbbox())
                f = f.resize((round(f.width*1.2), round(f.height*1.2)), Image.LANCZOS)
                left, top = rest[1] + 2, rest[2] - 24
            hires('sprite', f'{prefix}{letter}0', f, 3, (round(-left*3), round((32-top)*3)))
        return
    for letter in 'ABCD':
        im = Image.new('RGBA', (640, 400)); d = ImageDraw.Draw(im); draw(d, letter)
        im = shade(im).resize((320, 200), Image.LANCZOS)
        weapon_sprite(f'{prefix}{letter}0', im)

def S(d, pts, fill): d.polygon([(x*2, y*2) for x, y in pts], fill=fill)
def L(d, a, b, fill, w): 
    d.line((a[0]*2, a[1]*2, b[0]*2, b[1]*2), fill=fill, width=w*2)
    for x, y in (a, b): d.ellipse(((x-w/2)*2, (y-w/2)*2, (x+w/2)*2, (y+w/2)*2), fill=fill)
def hand(d, x, y, sleeve=CLOTH, skin=SKIN):
    S(d, [(x-6, y+14), (x+34, y+8), (x+74, 205), (x+18, 205)], sleeve)
    L(d, (x+6, y+8), (x+22, y+16), skin, 24)
    for i in range(4): L(d, (x-12, y-6+i*9), (x+10, y-10+i*9), skin, 8)

def pitchfork(d, f):
    dx, dy = {'A':(0,0), 'B':(22,22), 'C':(-30,-34), 'D':(6,-52)}[f]
    L(d, (268+dx, 232+dy), (182+dx, 98+dy), WOOD, 11)
    L(d, (158+dx, 112+dy), (208+dx, 80+dy), IRON, 8)
    for bx, by in ((159, 111), (183, 96), (207, 81)):
        S(d, [(bx+dx-4, by+dy), (bx+dx+3, by+dy-4), (bx+dx-27, by+dy-58)], STEEL)
    hand(d, 232+dx, 168+dy)
def bayonet(d, f):
    dx, dy = {'A':(0,0), 'B':(30,14), 'C':(-48,-30), 'D':(-90,6)}[f]
    S(d, [(214+dx, 146+dy), (232+dx, 140+dy), (176+dx, 62+dy), (172+dx, 80+dy)], STEEL)
    L(d, (206+dx, 152+dy), (240+dx, 138+dy), BRASS, 7)
    L(d, (224+dx, 146+dy), (248+dx, 178+dy), DARK, 14)
    hand(d, 228+dx, 156+dy)
def sickle(d, f):
    dx, dy = {'A':(0,0), 'B':(40,-20), 'C':(-50,0), 'D':(-110,30)}[f]
    L(d, (252+dx, 190+dy), (214+dx, 118+dy), WOOD, 11)
    pts = [(214+dx+52*math.cos(t)-44, 118+dy+46*math.sin(t)-20) for t in np.linspace(.4, -2.9, 14)]
    for i in range(len(pts)-1): L(d, pts[i], pts[i+1], STEEL, max(2, 12-i))
    hand(d, 232+dx, 160+dy, DARK, PALE)
def cross(d, f):
    dx, dy = {'A':(0,0), 'B':(10,-44), 'C':(-66,36), 'D':(-30,20)}[f]
    L(d, (252+dx, 200+dy), (200+dx, 72+dy), IRON, 15)
    L(d, (182+dx, 112+dy), (240+dx, 88+dy), IRON, 15)
    L(d, (212+dx, 100+dy), (216+dx, 108+dy), BRASS, 10)
    hand(d, 228+dx, 158+dy, DARK)
def revolver(d, f):
    dx, dy = {'A':(0,0), 'B':(2,6), 'C':(10,18), 'D':(-8,10)}[f]
    if f in 'BD':
        c = (158+dx, 82+dy)
        S(d, [(c[0]+r*math.cos(i*math.pi/7), c[1]+r*math.sin(i*math.pi/7)) for i, r in enumerate([34, 12]*7)], FIRE)
    S(d, [(152+dx, 102+dy), (168+dx, 100+dy), (190+dx, 148+dy), (168+dx, 156+dy)], STEEL)
    L(d, (184+dx, 156+dy), (196+dx, 164+dy), IRON, 30)
    L(d, (196+dx, 172+dy), (214+dx, 196+dy), WOOD, 18)
    hand(d, 200+dx, 168+dy)
    if f == 'D': hand(d, 150, 160)
def shotgun(d, f):
    dx, dy = {'A':(0,0), 'B':(8,16), 'C':(12,30), 'D':(14,20)}[f]
    for ox, on in ((-13, f in 'BC'), (11, f == 'C')):
        if on:
            c = (160+ox+dx, 84+dy)
            S(d, [(c[0]+r*math.cos(i*math.pi/7), c[1]+r*math.sin(i*math.pi/7)) for i, r in enumerate([38, 14]*7)], FIRE)
    if f == 'D':
        L(d, (150+dx, 128), (196, 170), IRON, 20); L(d, (170+dx, 120), (216, 160), IRON, 20)
    else:
        L(d, (147+dx, 110+dy), (194+dx, 180+dy), IRON, 21); L(d, (171+dx, 108+dy), (214+dx, 176+dy), IRON, 21)
        for x in (147, 171): d.ellipse(((x+dx-7)*2, (110+dy-6)*2, (x+dx+7)*2, (110+dy+6)*2), fill=(8, 6, 8, 255))
    L(d, (208+dx, 182+dy), (246+dx, 214), WOOD, 34)
    hand(d, 138+dx, 164+dy); hand(d, 216+dx, 174+dy)
def blunder(d, f):
    dx, dy = {'A':(0,0), 'B':(10,20), 'C':(16,38), 'D':(-20,44)}[f]
    if f == 'B':
        c = (150+dx, 76+dy)
        S(d, [(c[0]+r*math.cos(i*math.pi/8), c[1]+r*math.sin(i*math.pi/8)) for i, r in enumerate([46, 18]*8)], FIRE)
    L(d, (164+dx, 112+dy), (222+dx, 188+dy), IRON, 28)
    L(d, (152+dx, 98+dy), (164+dx, 112+dy), BRASS, 42)
    d.ellipse(((142+dx)*2, (86+dy)*2, (168+dx)*2, (108+dy)*2), fill=(10, 8, 8, 255))
    for t in (.3, .65): 
        x, y = 164+58*t+dx, 112+76*t+dy; L(d, (x-17, y+10), (x+17, y-12), BRASS, 5)
    for x, y in ((145, 90), (158, 84), (164, 92)): L(d, (x+dx, y+dy), (x+dx-7, y+dy-14), STEEL, 3)
    L(d, (222+dx, 190+dy), (250+dx, 214), WOOD, 30)
    hand(d, 158+dx, 168+dy); hand(d, 222+dx, 178+dy)
def dynamite(d, f):
    dx, dy = {'A':(0,0), 'B':(0,-6), 'C':(36,-30), 'D':(-60,-20)}[f]
    if f == 'D': hand(d, 226+dx, 160+dy); return
    for i in range(3):
        L(d, (214+dx+i*12, 180+dy+i*3), (188+dx+i*12, 104+dy+i*3), (150, 28, 20, 255), 11)
    L(d, (196+dx, 138+dy), (232+dx, 130+dy), WOOD, 6); L(d, (200+dx, 106+dy), (192+dx, 80+dy), DARK, 3)
    if f in 'BC':
        c = (190+dx, 76+dy)
        S(d, [(c[0]+r*math.cos(i*math.pi/6), c[1]+r*math.sin(i*math.pi/6)) for i, r in enumerate([20, 7]*6)], FIRE)
    hand(d, 208+dx, 156+dy)
def tommy(d, f):
    dx, dy = {'A':(0,0), 'B':(0,4), 'C':(-4,10), 'D':(0,6)}[f]
    L(d, (160+dx, 170+dy), (260+dx, 108+dy), WOOD, 14); L(d, (230+dx, 112+dy), (330+dx, 78+dy), IRON, 9)
    d.ellipse((2*(214+dx), 2*(126+dy), 2*(250+dx), 2*(166+dy)), fill=IRON, outline=(20, 20, 20, 255), width=3)
    L(d, (250+dx, 128+dy), (258+dx, 160+dy), IRON, 6)
    if f in 'BD':
        S(d, [(332+dx, 78+dy), (372+dx, 56+dy), (356+dx, 78+dy), (376+dx, 100+dy)], FIRE)
    hand(d, 196+dx, 146+dy)
weapon('PTOM', 'bron_tommy', tommy)
def kolk(d, f):
    dx, dy = {'A':(0,0), 'B':(0,10), 'C':(0,16), 'D':(0,4)}[f]
    L(d, (150, 190+dy), (210, 120+dy), WOOD, 16); L(d, (110, 122+dy), (250, 148+dy), IRON, 8); L(d, (180, 150+dy), (186, 70+dy), STEEL, 5)
    if f in 'AD': L(d, (180, 148+dy), (184, 62+dy), (200, 180, 120, 255), 4)
    if f == 'B': S(d, [(184, 60), (196, 30), (176, 40)], FIRE)
    hand(d, 170, 170+dy)
def kadz(d, f):
    dx, dy = {'A':(0,0), 'B':(0,6), 'C':(0,10), 'D':(0,16)}[f]
    L(d, (170, 196+dy), (214, 130+dy), BRASS, 18); d.ellipse((2*196, 2*(96+dy), 2*240, 2*(142+dy)), fill=BRASS, outline=(40, 30, 10, 255), width=3)
    L(d, (216, 100+dy), (232, 50+dy), IRON, 8); d.line((2*130, 2*(160+dy), 2*190, 2*(150+dy)), fill=(60, 60, 60, 255), width=6)
    if f in 'BC': S(d, [(224, 48+dy), (262, 20+dy), (250, 52+dy), (286, 56+dy), (240, 74+dy)], FIRE)
    if f == 'D': S(d, [(224, 48), (250, -10), (290, 20), (270, 60)], FIRE)
    hand(d, 178, 168+dy)
weapon('PKOL', 'bron_kolkownica', kolk)
weapon('PKAD', 'bron_kadzielnica', kadz)
weapon('PDYN', 'bron_dynamit', dynamite)
for pre, an, fn in (('PFRK','bron_widly',pitchfork), ('PBAY','bron_bagnet',bayonet), ('PSIC','bron_sierp',sickle),
                    ('PCRS','bron_krzyz',cross), ('PRVL','bron_rewolwer',revolver), ('POBR','bron_obrzyn',shotgun), ('PSAM','bron_samopal',blunder)):
    weapon(pre, an, fn)

a = art('dlon_magia')
if a: fit(cells(a, 3, 1)[0][2], 384).save('pk3/graphics/PMHAND.png')
else:
    im, d = canvas(192, 192); d.polygon([(0, 192), (0, 130), (50, 96), (100, 140), (60, 192)], fill=CLOTH)
    d.ellipse((34, 74, 110, 152), fill=SKIN)
    for x, y in ((58, 14), (86, 22), (112, 48), (130, 84)): d.line((70+(x-60)//3, 110, x, y), fill=SKIN, width=17)
    d.line((60, 120, 30, 62), fill=SKIN, width=18)
    im = shade(im); d = ImageDraw.Draw(im)
    for x, y in ((40, 40), (76, 6), (116, 14), (150, 56), (168, 92)):
        d.line((x, y, x+16, y-10), fill=(190, 255, 225, 255), width=4)
    im.save('pk3/graphics/PMHAND.png')

# ---------- wrogowie ----------
def person(pose, coat, head, hat, item, legs=DARK, W=96, H=128):
    im, d = canvas(W, H)
    s = {'A':-8, 'B':0, 'C':8, 'D':0}.get(pose, 0); bob = 2 if pose in 'BD' else 0
    lean = 6 if pose == 'G' else 0
    for sx, o in ((34, s), (52, -s)):
        d.polygon([(sx, 88), (sx+11, 88), (sx+10+o//2, 122), (sx+o//2, 122)], fill=legs)
        d.ellipse((sx-3+o//2, 116, sx+13+o//2, 127), fill=(20, 14, 12, 255))
    d.polygon([(30+lean, 36+bob), (66+lean, 36+bob), (74, 100), (60, 94), (50, 104), (38, 94), (22, 100)], fill=coat)
    d.line((48+lean, 44+bob, 49, 92), fill=(30, 18, 16, 255), width=3)
    if hat == 'hood':
        d.ellipse((30+lean, 4+bob, 66+lean, 46+bob), fill=coat); d.ellipse((38+lean, 14+bob, 58+lean, 40+bob), fill=(14, 8, 10, 255))
    else:
        d.ellipse((37+lean, 14+bob, 59+lean, 40+bob), fill=head)
        if hat == 'bald':                                  # wisielec: pętla na szyi
            d.arc((34+lean, 30+bob, 62+lean, 46+bob), 0, 200, fill=(176, 150, 100, 255), width=4)
            d.line((60+lean, 40+bob, 70, 84), fill=(176, 150, 100, 255), width=3)
        elif hat == 'bowler': d.ellipse((38+lean, 6+bob, 58+lean, 24+bob), fill=DARK); d.line((31+lean, 18+bob, 65+lean, 18+bob), fill=DARK, width=5)
        else: d.rectangle((36+lean, 6+bob, 60+lean, 18+bob), fill=(26, 30, 56, 255)); d.line((34+lean, 19+bob, 62+lean, 19+bob), fill=BRASS, width=4)
    eye = (255, 210, 50, 255) if hat == 'hood' else (210, 30, 20, 255)
    for x in (43, 52): d.ellipse((x+lean, 24+bob, x+3+lean, 27+bob), fill=eye)
    attack = pose in 'EF'
    # ramiona
    if attack and item != 'case':
        for sx in (30, 66): d.line((sx, 44, 48, 62), fill=coat, width=11)
        d.ellipse((41, 56, 55, 72), fill=head); d.rectangle((43, 54, 53, 66), fill=IRON); d.ellipse((45, 57, 51, 63), fill=(5, 5, 5, 255))
        if pose == 'F': d.polygon([(48+r*math.cos(i*math.pi/6), 60+r*math.sin(i*math.pi/6)) for i, r in enumerate([24, 9]*6)], fill=FIRE)
    else:
        swing = -34 if pose == 'E' else (16 if pose == 'F' else s//2)
        d.line((31+lean, 42+bob, 20, 66+swing), fill=coat, width=11); d.ellipse((15, 62+swing, 27, 74+swing), fill=head)
        d.line((65+lean, 42+bob, 76, 68-s//2), fill=coat, width=11); d.ellipse((70, 64-s//2, 81, 76-s//2), fill=head)
        if item == 'case':
            y = 68+swing; d.rectangle((4, y, 34, y+22), fill=(120, 76, 36, 255)); d.line((4, y+7, 34, y+7), fill=BRASS, width=2); d.arc((12, y-8, 26, y+6), 180, 360, fill=DARK, width=3)
        elif item == 'rope': d.line((76, 70-s//2, 88, 108-s//2), fill=(176, 150, 100, 255), width=3)
        elif item == 'spade':
            d.line((75, 30-s//2, 78, 108-s//2), fill=WOOD, width=5); d.polygon([(66, 8), (86, 8), (84, 32), (68, 32)], fill=STEEL)
        else: d.line((76, 70-s//2, 82, 88-s//2), fill=IRON, width=6)
    if pose == 'G':
        for _ in range(5):
            x, y = random.randint(34, 62), random.randint(40, 66); d.ellipse((x, y, x+7, y+6), fill=(150, 0, 0, 255))
    return im

def pile(spread, n, coat, W=144, H=72):
    im, d = canvas(W, H)
    for _ in range(n):
        x = random.gauss(W/2, spread); y = random.randint(H-28, H-8); s = random.randint(3, 9)
        d.ellipse((x-s, y-s*.6, x+s, y+s*.6), fill=random.choice([(140, 8, 8, 255), (92, 0, 0, 255), coat, PALE]))
    return im

def enemy(prefix, artname, coat, head, hat, item, tall=64, figure=None):
    figure = figure or (lambda p: person(p, coat, head, hat, item))
    size = (round(tall*.75), tall)
    def out(name, im, scale, mirror_off=True):
        if scale == 1:
            png(f'pk3/sprites/{name}.png', im, (im.width//2, im.height-1))
        else: hires('sprite', name, im, scale, (im.width//2, im.height-3))
    walk = art(artname+'_chod')
    k = 3
    if walk:
        g = cells(walk, 4, 5); ref = g[0][0].getbbox(); hpx = ref[3]-ref[1]; scale = tall*k/hpx
        for r, row in enumerate(g):
            for letter, f in zip('ABCD', row):
                f = f.crop(f.getbbox()); f = f.resize((round(f.width*scale), round(f.height*scale)), Image.LANCZOS)
                if letter in 'BD':
                    up = Image.new('RGBA', (f.width, f.height+3)); up.alpha_composite(f, (0, 0)); f = up
                rot = {0:'1', 1:f'2{letter}8', 2:f'3{letter}7', 3:f'4{letter}6', 4:'5'}[r]
                out(f'{prefix}{letter}{rot}', f, k)
    else:
        for p in 'ABCD':
            im = shade(figure(p)).resize(size, Image.LANCZOS); out(f'{prefix}{p}0', im, 1)
    for sheet, letters, cols in (('_atak', 'EFG', 4), ('_smierc', 'HIJ', 6), ('_strzepy', 'KLM', 5)):
        a = art(artname+sheet)
        if a:
            fr = cells(a, cols, 1)[0]
            pick = {'EFG':(0,1,2), 'HIJ':(1,3,5), 'KLM':(0,2,4)}[letters]
            base = fr[0].getbbox(); scale = tall*k/(base[3]-base[1])
            for letter, i in zip(letters, pick):
                f = fr[i].crop(fr[i].getbbox()); f = f.resize((max(1, round(f.width*scale)), max(1, round(f.height*scale))), Image.LANCZOS)
                out(f'{prefix}{letter}0', f, k)
            continue
        if walk and sheet in ('_atak', '_smierc'):
            front = [f.crop(f.getbbox()) for f in g[0]]
            front = [f.resize((round(f.width*scale), round(f.height*scale)), Image.LANCZOS) for f in front]
            if sheet == '_atak':
                out(f'{prefix}E0', front[0], k)
                fire = Image.new('RGBA', (front[0].width+40, front[0].height)); fire.alpha_composite(front[0], (20, 0))
                cx, cy = 20 + front[0].width*0.3, front[0].height*0.62
                ImageDraw.Draw(fire).polygon([(cx+r*math.cos(i*math.pi/7), cy+r*math.sin(i*math.pi/7)) for i, r in enumerate([30, 11]*7)], fill=(255, 196, 60, 255))
                out(f'{prefix}F0', fire, k)
                hurt = np.array(front[1]).astype(float); hurt[..., 0] = np.minimum(255, hurt[..., 0]*1.5+40); hurt[..., 1:3] *= .6
                out(f'{prefix}G0', Image.fromarray(hurt.astype(np.uint8), 'RGBA'), k)
            else:
                for p, ang in zip('HIJ', (28, 62, 90)):
                    r = front[0].rotate(ang, expand=True, resample=Image.BICUBIC); r = r.crop(r.getbbox())
                    if p == 'J':
                        blood, d = canvas(r.width+40, r.height+16); d.ellipse((0, r.height-48, r.width+39, r.height+15), fill=(92, 0, 0, 255))
                        blood.alpha_composite(r, (20, 0)); r = blood
                    out(f'{prefix}{p}0', r, k)
        elif sheet == '_atak':
            for p in 'EFG':
                out(f'{prefix}{p}0', shade(figure(p)).resize(size, Image.LANCZOS), 1)
        elif sheet == '_smierc':
            base = figure('G')
            for p, ang in zip('HIJ', (28, 62, 90)):
                r = base.rotate(ang, expand=True, resample=Image.BICUBIC); r = r.crop(r.getbbox())
                if p == 'J':
                    blood, d = canvas(r.width+20, r.height+8); d.ellipse((0, r.height-24, r.width+19, r.height+7), fill=(100, 0, 0, 255))
                    blood.alpha_composite(r, (10, 0)); r = blood
                r = shade(r).resize((max(1, round(r.width*tall/128)), max(1, round(r.height*tall/128))), Image.LANCZOS); out(f'{prefix}{p}0', r, 1)
        else:
            for p, s, n in (('K', 10, 40), ('L', 22, 70), ('M', 30, 90)):
                im = shade(pile(s, n, coat)).resize((72, 36), Image.LANCZOS); out(f'{prefix}{p}0', im.crop(im.getbbox()), 1)
    gw = art(artname+'_gwizdek')
    if gw and walk:
        for letter, f in zip('NOP', cells(gw, 3, 1)[0]):
            f = f.crop(f.getbbox()); f = f.resize((max(1, round(f.width*scale)), max(1, round(f.height*scale))), Image.LANCZOS)
            out(f'{prefix}{letter}0', f, k)
    elif prefix in ('ZAWI', 'MAYO', 'BELM', 'DOCT', 'OSSU', 'PAST'):
        for letter in 'NOP':
            out(f'{prefix}{letter}0', shade(figure('E')).resize(size, Image.LANCZOS), 1)
enemy('KULT', 'kultysta', ROBE, SKIN, 'hood', 'gun')
enemy('PASA', 'pasazer', (86, 80, 66, 255), (150, 160, 130, 255), 'bowler', 'case')
enemy('KOND', 'konduktor', (34, 40, 78, 255), (170, 168, 150, 255), 'cap', 'gun')
enemy('WISI', 'wisielec', (122, 120, 112, 255), (148, 168, 180, 255), 'bald', 'rope', tall=68)
enemy('GRAB', 'grabarz', (44, 40, 34, 255), (156, 140, 120, 255), 'bowler', 'spade', tall=96)
def dog(p):
    im, d = canvas(128, 96); s = {'A':12, 'B':2, 'C':-8, 'D':2}.get(p, 0); lift = -14 if p == 'F' else 0
    flesh = (150, 46, 40, 255); sinew = (206, 150, 130, 255)
    for x, o in ((34, -s), (50, s), (74, -s), (90, s)):
        d.line((x, 58+lift, x+o, 92+lift//2), fill=flesh, width=9)
    d.ellipse((24, 34+lift, 100, 72+lift), fill=flesh)
    for x in range(40, 90, 10): d.arc((x, 38+lift, x+14, 68+lift), 90, 270, fill=sinew, width=3)
    d.ellipse((42, 18+lift, 86, 60+lift), fill=flesh)                       # łeb na wprost
    d.polygon([(46, 26+lift), (40, 6+lift), (58, 22+lift)], fill=flesh); d.polygon([(82, 26+lift), (88, 6+lift), (70, 22+lift)], fill=flesh)
    for x in (52, 70): d.ellipse((x, 30+lift, x+6, 36+lift), fill=(255, 214, 60, 255))
    jaw = 16 if p in 'EF' else 8
    d.rectangle((52, 44+lift, 76, 44+jaw+lift), fill=(20, 4, 4, 255))
    for x in range(53, 75, 6): d.polygon([(x, 44+lift), (x+5, 44+lift), (x+2, 50+lift)], fill=(232, 224, 200, 255))
    if p == 'G': d.ellipse((50, 56+lift, 70, 70+lift), fill=(110, 0, 0, 255))
    return im
enemy('RZEZ', 'rzeznik', (150, 142, 130, 255), (170, 130, 110, 255), 'none', 'cleaver', tall=100)
enemy('TOPI', 'topielec', (84, 100, 70, 255), (130, 150, 120, 255), 'bald', 'hook', tall=68)
enemy('ZAWI', 'zawiadowca', (22, 22, 28, 255), (200, 196, 184, 255), 'cap', 'gun', tall=108)
def chest(p):
    im, d = canvas(128, 96); hop = {'B': 6, 'C': 0, 'D': 6}.get(p, 0); wood = (120, 78, 40, 255); dark = (62, 38, 18, 255)
    open_ = p in 'EFHIJ'
    d.rectangle((24, 50-hop, 104, 88-hop), fill=wood, outline=dark, width=3)
    for x in (40, 88): d.rectangle((x, 50-hop, x+6, 88-hop), fill=(80, 80, 76, 255))
    if open_:
        d.polygon([(24, 50-hop), (104, 50-hop), (110, 20-hop), (18, 20-hop)], fill=wood, outline=dark)
        d.rectangle((28, 46-hop, 100, 56-hop), fill=(24, 4, 4, 255))
        for x in range(30, 100, 10): d.polygon([(x, 46-hop), (x+5, 46-hop), (x+2, 54-hop)], fill=(232, 224, 200, 255)); d.polygon([(x, 56-hop), (x+5, 56-hop), (x+2, 48-hop)], fill=(232, 224, 200, 255))
        d.ellipse((46, 52-hop, 56, 60-hop), fill=(255, 214, 60, 255)); d.ellipse((72, 52-hop, 82, 60-hop), fill=(255, 214, 60, 255))
    else:
        d.rectangle((24, 36-hop, 104, 52-hop), fill=(138, 90, 46, 255), outline=dark, width=3)
        d.rectangle((58, 44-hop, 70, 56-hop), fill=(200, 170, 60, 255))
    return im
enemy('WAIL', 'placzka', (200, 200, 210, 255), (214, 214, 224, 255), 'none', 'none', tall=66)
enemy('MIMI', 'mimik', (120, 78, 40, 255), SKIN, 'none', 'none', tall=40, figure=chest)
enemy('SHAD', 'cien', (20, 20, 30, 255), (60, 60, 80, 255), 'hood', 'none', tall=68)
enemy('SURG', 'chirurg', (210, 214, 206, 255), (200, 170, 150, 255), 'bald', 'cleaver', tall=72)
enemy('BELM', 'dzwonnik', (74, 60, 44, 255), (150, 130, 110, 255), 'hood', 'none', tall=112)
enemy('BONE', 'kosciotrup', (190, 184, 164, 255), (222, 216, 196, 255), 'none', 'none', tall=64)
enemy('OSSU', 'kolos', (176, 170, 150, 255), (214, 208, 186, 255), 'none', 'none', tall=112)
enemy('PAST', 'pasterz', (96, 96, 100, 255), (190, 186, 176, 255), 'hood', 'none', tall=116)
enemy('DOCT', 'doktor', (216, 218, 210, 255), (196, 170, 150, 255), 'bald', 'cleaver', tall=96)
enemy('MAYO', 'burmistrz', (36, 30, 40, 255), (190, 176, 160, 255), 'bowler', 'gun', tall=88)
enemy('PIES', 'pies', (150, 46, 40, 255), SKIN, 'none', 'none', tall=46, figure=dog)

# ---------- cmentarz: ozdoby, ręce, klucze ----------
def prop(name, w, h, draw, artname=None, idx=0, cols=1, height=None, center=False, rot=0):
    a = art(artname) if artname else None
    if a:
        c = cells(a, cols, 1)[0][idx]
        if rot: c = c.rotate(rot, expand=True)
        f = fit(c, (height or h)*4); hires('sprite', name, f, 4, (f.width//2, f.height//2 if center else f.height-2)); return
    im, d = canvas(w*2, h*2); draw(d); png(f'pk3/sprites/{name}.png', shade(im).resize((w, h), Image.LANCZOS), (w//2, h-1))
BARK=(62,48,42,255); ASH=(150,148,152,255)
def tree(d):
    d.polygon([(52, 255), (60, 110), (74, 110), (82, 255)], fill=BARK)
    for a_, b_, w_ in (((66,130),(20,60),11), ((66,120),(112,44),11), ((66,110),(62,8),9), ((34,80),(6,74),6), ((34,80),(34,30),5), ((96,70),(126,66),6), ((96,70),(90,18),5), ((62,50),(36,14),4)):
        d.line((a_, b_), fill=BARK, width=w_)
prop('DTREA0', 64, 128, tree, 'cmentarz_dekoracje', 0, 5, 144)
def scross(d): d.rectangle((24, 4, 40, 127), fill=ASH); d.rectangle((8, 28, 56, 44), fill=ASH); d.rectangle((14, 116, 50, 127), fill=ASH)
prop('DCRSA0', 32, 64, scross, 'cmentarz_dekoracje', 1, 5, 68)
def angel(d):
    d.rectangle((24, 160, 72, 191), fill=ASH)
    d.polygon([(48, 60), (20, 160), (76, 160)], fill=ASH); d.ellipse((34, 28, 62, 62), fill=ASH)
    d.polygon([(34, 70), (2, 20), (10, 110), (30, 124)], fill=(122, 120, 128, 255)); d.polygon([(62, 70), (94, 20), (86, 110), (66, 124)], fill=(122, 120, 128, 255))
prop('DANGA0', 48, 96, angel, 'cmentarz_dekoracje', 2, 5, 104)
def lantern(d):
    d.rectangle((22, 40, 28, 143), fill=IRON); d.rectangle((14, 136, 36, 143), fill=IRON)
    d.rectangle((12, 8, 38, 42), fill=IRON); d.rectangle((16, 14, 34, 36), fill=(236, 214, 110, 255)); d.polygon([(8, 10), (25, 0), (42, 10)], fill=IRON)
prop('DLANA0', 25, 72, lantern, 'cmentarz_dekoracje', 3, 5, 76)
def candles(d):
    for x, h_ in ((6, 24), (18, 36), (30, 18)):
        d.rectangle((x, 44-h_, x+8, 44), fill=(214, 204, 176, 255)); d.polygon([(x+1, 42-h_), (x+4, 32-h_), (x+7, 42-h_)], fill=FIRE)
    d.ellipse((8, 34, 34, 47), fill=(176, 166, 140, 255))
prop('DCANA0', 20, 24, candles, 'cmentarz_dekoracje', 4, 5, 26)
for i, (nm, up) in enumerate((('REKAA0', 44), ('REKAB0', 0))):
    def arm(d, up=up):
        d.polygon([(30, 127), (34, 64+up), (54, 64+up), (60, 127)], fill=(112, 124, 96, 255))
        d.ellipse((26, 46+up, 62, 74+up), fill=(130, 142, 110, 255))
        for x, y in ((18, 20), (36, 6), (54, 10), (72, 30)): d.line((44, 58+up, x, y+up), fill=(130, 142, 110, 255), width=9)
        d.ellipse((12, 110, 80, 127), fill=(54, 46, 36, 255))
    prop(nm, 40, 64, arm, 'reka_z_grobu', i, 2, 34 if i == 0 else 42)
def stakespr(d):
    d.line((2, 4, 60, 4), fill=(210, 190, 140, 255), width=4); d.polygon([(60, 0), (72, 4), (60, 8)], fill=STEEL)
prop('STAKA0', 36, 4, stakespr)
def tompick(d):
    d.line((4, 20, 54, 8), fill=WOOD, width=8); d.line((30, 10, 62, 2), fill=IRON, width=5); d.ellipse((24, 12, 42, 30), fill=IRON)
prop('PTOPA0', 32, 16, tompick, 'przedmioty_bronie', 0, 5, 16)
def kolkpick(d):
    d.line((4, 24, 46, 8), fill=WOOD, width=7); d.line((14, 8, 40, 26), fill=IRON, width=4); d.line((10, 16, 58, 16), fill=STEEL, width=3)
prop('PKOPA0', 32, 16, kolkpick, 'przedmioty_bronie', 1, 5, 16)
def kadzpick(d):
    d.ellipse((14, 4, 44, 34), fill=BRASS, outline=(40, 30, 10, 255), width=2); d.line((29, 34, 29, 60), fill=IRON, width=4); d.ellipse((24, 56, 34, 64), fill=BRASS)
prop('PKAPA0', 24, 24, kadzpick, 'przedmioty_bronie', 2, 5, 24)
def oilpick(d):
    d.rectangle((8, 8, 36, 52), fill=(70, 60, 30, 255), outline=(20, 16, 6, 255), width=2); d.rectangle((14, 2, 30, 10), fill=(110, 100, 40, 255)); d.rectangle((12, 24, 32, 38), fill=(200, 150, 40, 255))
prop('POILA0', 16, 20, oilpick, 'przedmioty_amunicja', 1, 5, 20)
def cleaver(d):
    d.rectangle((14, 22, 20, 60), fill=WOOD); d.polygon([(2, 4), (30, 4), (32, 30), (6, 30)], fill=STEEL)
prop('CLVRA0', 16, 16, cleaver, 'przedmioty_rekwizyty', 2, 5, 16, center=True)
def cleaver2(d):
    d.rectangle((4, 14, 42, 20), fill=WOOD); d.polygon([(40, 2), (62, 6), (60, 32), (38, 30)], fill=STEEL)
prop('CLVRB0', 16, 16, cleaver2, 'przedmioty_rekwizyty', 2, 5, 16, center=True, rot=90)
def notesprite(d):
    d.polygon([(8, 4), (56, 8), (52, 56), (4, 52)], fill=(222, 208, 170, 255), outline=(90, 70, 40, 255)); [d.line((12, 14+i*9, 46, 16+i*9), fill=(60, 44, 30, 255), width=2) for i in range(4)]
prop('NOTEA0', 24, 20, notesprite, 'przedmioty_rekwizyty', 0, 5, 20)
def booksprite(d):
    d.rectangle((6, 14, 58, 52), fill=(70, 14, 14, 255), outline=(190, 160, 70, 255), width=3); d.rectangle((14, 22, 50, 32), fill=(190, 160, 70, 255)); d.line((32, 14, 32, 52), fill=(30, 6, 6, 255), width=3)
prop('BOOKA0', 28, 20, booksprite, 'przedmioty_rekwizyty', 1, 5, 20)
def handicon(d):
    d.polygon([(20, 60), (14, 30), (22, 8), (30, 28), (34, 4), (42, 28), (48, 10), (52, 34), (60, 20), (50, 60)], fill=(214, 190, 150, 255), outline=(200, 150, 40, 255))
prop('USEIA0', 24, 24, handicon, 'ikona_uzyj', 0, 2, 10, center=True)
prop('USEIB0', 24, 24, handicon, 'ikona_uzyj', 1, 2, 12, center=True)
def plate(name):
    def f(d):
        d.rectangle((2, 4, 125, 59), fill=(150, 118, 60, 255), outline=(60, 40, 14, 255), width=4)
        try:
            from PIL import ImageFont
            fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', 17)
            d.text((64, 32), name, font=fnt, fill=(40, 24, 8, 255), anchor='mm')
        except Exception:
            d.rectangle((20, 26, 108, 36), fill=(40, 24, 8, 255))
    return f
for i, nm in enumerate(('Anna Brzoza', 'Marta Wilk', 'Jan Kowal')): prop(f'PLT{i+1}A0', 40, 20, plate(nm))
def bonekey(d):
    d.ellipse((2, 2, 24, 26), fill=PALE); d.ellipse((7, 9, 12, 15), fill=(12, 8, 8, 255)); d.ellipse((15, 9, 20, 15), fill=(12, 8, 8, 255))
    d.rectangle((22, 11, 46, 17), fill=PALE); d.rectangle((38, 16, 46, 26), fill=PALE)
prop('PMKBA0', 24, 15, bonekey, 'przedmioty_amunicja', 3, 5, 15)
def sgun(d):
    d.line((4, 14, 46, 8), fill=IRON, width=7); d.line((4, 20, 46, 14), fill=IRON, width=7); d.polygon([(42, 6), (62, 14), (58, 28), (40, 20)], fill=WOOD)
prop('PSGPA0', 32, 16, sgun, 'przedmioty_bronie', 3, 5, 16)
def dpick(d):
    for i in range(3): d.rectangle((6+i*10, 8, 14+i*10, 34), fill=(160, 30, 22, 255))
    d.rectangle((4, 18, 36, 24), fill=WOOD); d.line((20, 8, 26, 0), fill=(230, 220, 190, 255), width=2)
prop('PDYPA0', 20, 18, dpick, 'przedmioty_amunicja', 2, 5, 18, center=True)
def skull(d):
    d.ellipse((6, 2, 42, 34), fill=(226, 214, 180, 255)); d.rectangle((16, 28, 32, 44), fill=(226, 214, 180, 255))
    for x in (13, 27): d.ellipse((x, 13, x+9, 23), fill=(220, 30, 16, 255))
    for x in (19, 24, 29): d.line((x, 36, x, 44), fill=(30, 14, 10, 255), width=2)
prop('PFURA0', 24, 24, skull, 'przedmioty_amunicja', 4, 5, 24)
def clod(d):
    d.ellipse((4, 6, 28, 28), fill=(74, 56, 38, 255)); d.ellipse((2, 2, 14, 14), fill=(96, 74, 50, 255)); d.ellipse((20, 4, 30, 14), fill=(52, 40, 28, 255))
prop('CLODA0', 16, 16, clod, 'przedmioty_rekwizyty', 3, 5, 16, center=True)

# ---------- przedmioty i pociski ----------
def item(name, w, h, draw, off=None, artidx=None, shaded=True):
    a = art('przedmioty') if artidx is not None else None
    if a:
        f = fit(cells(a, 5, 1)[0][artidx], h*4); hires('sprite', name, f, 4, (f.width//2, f.height-2 if off is None else f.height//2)); return
    im, d = canvas(w*2, h*2); draw(d)
    if shaded: im = shade(im)
    png(f'pk3/sprites/{name}.png', im.resize((w, h), Image.LANCZOS), off or (w//2, h-1))
def medkit(d):
    d.rectangle((2, 6, 45, 33), fill=(214, 204, 186, 255)); d.rectangle((20, 10, 27, 29), fill=(160, 12, 12, 255)); d.rectangle((14, 16, 33, 23), fill=(160, 12, 12, 255))
item('PMHPA0', 24, 18, medkit, artidx=0)
def ammobox(d):
    for x in range(4, 36, 8): d.rectangle((x, 0, x+5, 14), fill=(206, 164, 62, 255))
    d.rectangle((0, 8, 39, 27), fill=WOOD)
item('PMAMA0', 20, 14, ammobox, artidx=1)
def shells(d):
    for x in range(2, 36, 9): d.rectangle((x, 2, x+7, 18), fill=(160, 30, 24, 255)); d.rectangle((x, 16, x+7, 24), fill=BRASS)
prop('PMSHA0', 20, 13, shells, 'przedmioty_amunicja', 0, 5, 13)
def key(d):
    d.ellipse((2, 4, 22, 24), fill=BRASS); d.ellipse((8, 10, 16, 18), fill=(0, 0, 0, 0)); d.rectangle((20, 11, 46, 17), fill=BRASS)
    for x in (34, 42): d.rectangle((x, 16, x+4, 26), fill=BRASS)
item('PMKYA0', 24, 15, key, artidx=2)
def revp(d):
    d.rectangle((2, 4, 36, 11), fill=STEEL); d.ellipse((22, 2, 36, 18), fill=IRON); d.polygon([(32, 8), (46, 26), (36, 30), (26, 16)], fill=WOOD)
prop('PRVPA0', 24, 16, revp, 'przedmioty_bronie', 4, 5, 16)
def needle(d):
    d.line((2, 16, 30, 16), fill=(190, 255, 225, 255), width=4); d.ellipse((10, 9, 22, 23), fill=(80, 220, 170, 255))
item('NEDLA0', 16, 16, needle, off=(8, 8), artidx=3, shaded=False)
def holy(d):
    for r, c in ((22, (200, 50, 10, 255)), (15, (255, 140, 20, 255)), (8, (255, 240, 170, 255))):
        d.polygon([(24+rr*math.cos(i*math.pi/6), 24+rr*math.sin(i*math.pi/6)) for i, rr in enumerate([r, r*.6]*6)], fill=c)
item('HFIRA0', 24, 24, holy, off=(12, 12), artidx=4, shaded=False)
def tfork(d):
    for x in (16, 32, 48): d.line((x, 4, x, 28), fill=STEEL, width=4)
    d.line((16, 28, 48, 28), fill=STEEL, width=6); d.line((32, 28, 32, 62), fill=WOOD, width=8)
prop('THFKA0', 32, 32, tfork, 'przedmioty_rekwizyty', 4, 5, 32, center=True)

# ---------- postacie (podgląd w menu i karty) ----------
def hero(i):
    coat, hat = [((82, 84, 54, 255), 'cap'), ((58, 30, 74, 255), 'hair'), ((36, 32, 36, 255), 'none'), ((104, 80, 52, 255), 'beard')][i]
    im, d = canvas(96, 128)
    for sx in (34, 52): d.rectangle((sx, 86, sx+11, 124), fill=DARK); d.ellipse((sx-3, 118, sx+14, 127), fill=(30, 20, 14, 255))
    d.polygon([(30, 36), (66, 36), (76, 108 if i in (1, 2) else 96), (20, 108 if i in (1, 2) else 96)], fill=coat)
    head = PALE if i == 1 else SKIN
    if hat == 'hair': d.ellipse((30, 6, 66, 52), fill=(20, 14, 18, 255))
    d.ellipse((37, 12, 59, 40), fill=head)
    for x in (43, 52): d.ellipse((x, 23, x+3, 26), fill=(10, 10, 10, 255))
    d.line((30, 42, 18, 70), fill=coat, width=11); d.line((66, 42, 78, 70), fill=coat, width=11)
    for x in (13, 72): d.ellipse((x, 66, x+12, 78), fill=head)
    if i == 0: d.ellipse((32, 4, 64, 22), fill=(86, 92, 62, 255)); d.line((30, 18, 66, 18), fill=(70, 76, 50, 255), width=4); d.line((76, 76, 90, 40), fill=STEEL, width=5)
    if i == 1: d.arc((64, 40, 94, 74), 180, 40, fill=STEEL, width=6); d.ellipse((43, 46, 53, 56), fill=(220, 210, 190, 255))
    if i == 2: d.rectangle((78, 40, 84, 92), fill=IRON); d.rectangle((70, 52, 92, 58), fill=IRON); d.rectangle((44, 38, 52, 44), fill=(220, 215, 200, 255))
    if i == 3:
        d.polygon([(36, 30), (60, 30), (54, 62), (48, 54), (42, 62)], fill=(170, 164, 150, 255))
        d.line((84, 20, 84, 112), fill=WOOD, width=5)
        for x in (76, 84, 92): d.line((x, 4, x, 22), fill=STEEL, width=3)
        d.line((76, 22, 92, 22), fill=STEEL, width=3); d.ellipse((20, 26, 36, 40), fill=(14, 14, 18, 255)); d.polygon([(20, 30), (10, 34), (20, 36)], fill=BRASS)
    return shade(im)
sheet = art('postacie')
for i, p in enumerate(('PMCAA0', 'PMCBA0', 'PMCCA0', 'PMCDA0')):
    big = fit(cells(sheet, 4, 1)[0][i], 512) if sheet else None
    if big: hires('sprite', p, big, 9, (big.width//2, big.height-6))
    else: png(f'pk3/sprites/{p}.png', hero(i).resize((48, 64), Image.LANCZOS), (24, 63))
    card = Image.new('RGBA', (640, 360), (20, 10, 12, 255))
    f = fit(big if big else hero(i), 340); card.alpha_composite(f, ((640-f.width)//2, 10)); card.save(f'pk3/graphics/card{i+1}.png')

# ---------- ekrany ----------
def gradient(w, h, top, bot):
    g = np.linspace(0, 1, h)[:, None, None]
    return Image.fromarray(np.tile(np.array(top)*(1-g)+np.array(bot)*g, (1, w, 1)).astype(np.uint8), 'RGB').convert('RGBA')
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def logo(text, size):
    f = ImageFont.truetype(FONT, size); box = f.getbbox(text); w, h = box[2]-box[0]+24, box[3]-box[1]+24
    mask = Image.new('L', (w, h)); ImageDraw.Draw(mask).text((12-box[0], 12-box[1]), text, font=f, fill=255)
    fill = gradient(w, h, (236, 208, 160), (130, 8, 8))
    out = Image.new('RGBA', (w, h))
    edge = Image.fromarray((ndimage.binary_dilation(np.array(mask) > 80, iterations=max(2, size//22))*255).astype(np.uint8))
    out.paste((12, 2, 2, 255), (0, 0), edge); out.paste(fill, (0, 0), mask)
    return out
def procession(d, n, y, x0, x1):
    for i in range(n):
        x = x0 + (x1-x0)*i/n + random.randint(-6, 6); s = 1 - .6*i/n
        yy = y - 90*i/n
        d.ellipse((x-6*s, yy-44*s, x+6*s, yy-32*s), fill=(8, 4, 8, 255))
        d.polygon([(x-10*s, yy), (x, yy-36*s), (x+10*s, yy)], fill=(8, 4, 8, 255))
        d.line((x+9*s, yy-20*s, x+13*s, yy-48*s), fill=(60, 30, 16, 255), width=2)
        d.ellipse((x+9*s, yy-60*s, x+18*s, yy-46*s), fill=(255, 170, 40, 255))
def scene():
    im = gradient(960, 600, (10, 4, 18), (120, 30, 24)); d = ImageDraw.Draw(im)
    d.ellipse((690, 90, 810, 210), fill=(212, 104, 76, 255))
    for x, w, h in ((560, 60, 250), (620, 110, 180), (730, 60, 280), (500, 60, 130), (790, 70, 150)):
        d.rectangle((x, 470-h, x+w, 470), fill=(14, 6, 14, 255)); d.polygon([(x-6, 470-h), (x+w//2, 470-h-w*1.5), (x+w+6, 470-h)], fill=(14, 6, 14, 255))
    d.ellipse((652, 310, 698, 356), fill=(255, 150, 50, 255))
    d.polygon([(0, 440), (960, 470), (960, 600), (0, 600)], fill=(22, 12, 16, 255))
    for x in (40, 190, 340):
        d.rectangle((x, 370, x+135, 480), fill=(8, 6, 10, 255))
        for wx in range(x+12, x+120, 36): d.rectangle((wx, 392, wx+22, 424), fill=(214, 150, 60, 255))
        for wx in (x+28, x+106): d.ellipse((wx-18, 466, wx+18, 502), fill=(4, 2, 4, 255))
    procession(d, 16, 570, 420, 700)
    for y in (512, 540): d.line((0, y-14, 420, y), fill=(120, 110, 110, 255), width=3)
    return im
a = art('tytul_napis')
if a:
    h = round(a.width*9/16); title = a.crop((0, (a.height-h)//2, a.width, (a.height+h)//2)).resize((1280, 600), Image.LANCZOS)
    title.convert('RGB').save('pk3/graphics/TITLEPIC.png')
    m = logo('POPIELNA MSZA', 22); m.save('pk3/graphics/M_DOOM.png')
    a = None
else:
    a = art('tytul')
if a:
    h = round(a.width*9/16); title = a.crop((0, (a.height-h)//2, a.width, (a.height+h)//2)).resize((1280, 720), Image.LANCZOS)
    t = logo('POPIELNA MSZA', 92); title.alpha_composite(t, ((1280-t.width)//2, 14))
    title = title.resize((1280, 600), Image.LANCZOS)
else:
    title = scene(); t = logo('POPIELNA MSZA', 84); title.alpha_composite(t, ((960-t.width)//2, 36))
if not art('tytul_napis'):
    title.convert('RGB').save('pk3/graphics/TITLEPIC.png')
    m = logo('POPIELNA MSZA', 22); m.save('pk3/graphics/M_DOOM.png')
def intro(n):
    a = art(f'intro{n}')
    if a: im = a.resize((640, 360), Image.LANCZOS)
    elif n == 1:
        im = gradient(640, 360, (16, 8, 10), (50, 24, 18)); d = ImageDraw.Draw(im)
        for x in (60, 250, 440): d.rectangle((x, 90, x+140, 210), fill=(12, 18, 34, 255), outline=(150, 112, 50, 255), width=6)
        for x in range(30, 640, 130): d.rectangle((x, 240, x+90, 360), fill=(90, 22, 22, 255)); d.rectangle((x-6, 225, x+96, 250), fill=(120, 32, 28, 255))
        d.line((320, 0, 320, 56), fill=(60, 60, 60, 255), width=3); d.ellipse((300, 50, 340, 90), fill=(255, 196, 90, 255))
    elif n == 2:
        im = scene().crop((300, 150, 940, 510))
    else:
        im = gradient(640, 360, (20, 6, 16), (100, 30, 24)); d = ImageDraw.Draw(im)
        d.polygon([(0, 220), (640, 220), (640, 360), (0, 360)], fill=(20, 14, 16, 255))
        for x in (-200, 190, 420, 840): d.line((320+(x-320)*.04, 220, x, 360), fill=(150, 140, 140, 255), width=8)
        for y in (240, 268, 304, 350): d.line((320-(y-214)*2.1, y, 320+(y-214)*2.1, y), fill=(70, 44, 26, 255), width=int((y-214)/12))
        for x in range(90, 560, 26): d.ellipse((x, 280+(x % 52)//6, x+32, 298+(x % 52)//6), outline=(170, 170, 180, 255), width=5)
        d.ellipse((290, 262, 350, 322), fill=(130, 14, 14, 255)); d.ellipse((306, 278, 334, 306), outline=(220, 180, 100, 255), width=4)
        d.polygon([(260, 220), (290, 90), (320, 40), (350, 90), (380, 220)], fill=(10, 4, 10, 255))
    im.save(f'pk3/graphics/intro{n}.png')
for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12): intro(n)

# ---------- dźwięki ----------
def snd(name, dur, freq, noisy, decay):
    r = 22050; out = bytearray()
    for i in range(int(r*dur)):
        t = i/r; v = (1-noisy)*math.sin(2*math.pi*freq*t*(1-t)) + noisy*random.uniform(-1, 1)
        out += struct.pack('<h', int(24000*v*math.exp(-decay*t)))
    f = wave.open(f'pk3/sounds/{name}.wav', 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(bytes(out)); f.close()
snd('pmshot', .45, 90, .8, 11); snd('pmstab', .2, 200, .7, 18); snd('pmcast', .35, 900, .15, 9)
snd('pmbell', 2.2, 196, .02, 1.6); snd('pmsee', .5, 140, .25, 5); snd('pmpain', .25, 220, .3, 10); snd('pmdie', .7, 110, .35, 4); snd('pmgib', .5, 60, .85, 8)
open('pk3/sndinfo.txt', 'w').write(''.join(f'pm/{n} sounds/pm{n}.wav\n' for n in 'shot stab cast see pain die gib bell'.split()))
exec(open('audio.py', encoding='utf-8').read())
# ---------- mapy ----------
exec(open('maps.py', encoding='utf-8').read())
open('pk3/textures.txt', 'w').write(''.join(textures_lump))

shutil.rmtree('out', ignore_errors=True); os.makedirs('out')
with zipfile.ZipFile('out/popielna_msza.pk3', 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk('pk3'):
        for f in files: z.write(os.path.join(root, f), os.path.relpath(os.path.join(root, f), 'pk3'))
print('pk3 ok', os.path.getsize('out/popielna_msza.pk3'))
