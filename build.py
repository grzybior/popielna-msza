import os, io, struct, wave, random, math, zipfile, shutil
from PIL import Image, ImageDraw, PngImagePlugin
random.seed(7)
shutil.rmtree('pk3', ignore_errors=True)
for d in ['maps','sprites','textures','flats','sounds','graphics']: os.makedirs('pk3/'+d)
def put(n,s): open('pk3/'+n,'w',encoding='utf-8').write(s)

# ---------- graphics ----------
def png(path, im, off=None):
    info=PngImagePlugin.PngInfo()
    if off: info.add(b'grAb', struct.pack('>ii',*off))
    im.save(path, pnginfo=info)
def canvas(w,h):
    im=Image.new('RGBA',(w,h)); return im, ImageDraw.Draw(im)
def noise(base,var=12,size=(64,64)):
    im=Image.new('RGB',size)
    for x in range(size[0]):
        for y in range(size[1]):
            v=random.randint(-var,var); im.putpixel((x,y),tuple(max(0,min(255,c+v)) for c in base))
    return im
w=noise((78,48,30)); d=ImageDraw.Draw(w)
for x in range(0,64,16): d.line((x,0,x,63),fill=(38,22,14))
png('pk3/textures/PMWOOD.png',w)
win=noise((78,48,30),12,(128,128)); d=ImageDraw.Draw(win)
d.rectangle((24,28,104,80),fill=(14,18,34),outline=(150,115,50),width=4); d.line((64,28,64,80),fill=(150,115,50),width=3)
d.ellipse((82,36,94,48),fill=(200,200,180))
png('pk3/textures/PMWIND.png',win)
dr=noise((70,74,78),8,(64,128)); d=ImageDraw.Draw(dr); d.rectangle((6,6,57,121),outline=(30,30,32),width=3); d.ellipse((44,66,52,74),fill=(180,150,60))
png('pk3/textures/PMDOOR.png',dr)
sw=dr.copy(); d=ImageDraw.Draw(sw); d.rectangle((16,40,48,80),fill=(130,20,20))
png('pk3/textures/PMEXIT.png',sw)
png('pk3/textures/PMSEAT.png',noise((96,22,24)))
png('pk3/flats/PMFLOOR.png',noise((52,40,32)))
png('pk3/flats/PMCEIL.png',noise((34,28,26),6))

SKIN=(176,132,100,255); DARK=(30,26,30,255); ROBE=(72,18,24,255); STEEL=(150,152,160,255); WOOD=(110,72,40,255)
# weapons drawn on a 320x200 screen
def weapon(name, draw):
    im,d=canvas(320,200); draw(d); box=im.getbbox(); c=im.crop(box)
    png(f'pk3/sprites/{name}.png', c, (-box[0], 32-box[1]))
def fork(dy):
    def f(d):
        d.line((250,199,180,95+dy),fill=WOOD,width=14)
        d.line((158,108+dy,204,80+dy),fill=STEEL,width=8)
        for bx,by in ((158,108),(181,94),(204,80)):
            d.line((bx,by+dy,bx-22,by-48+dy),fill=STEEL,width=6)
        d.ellipse((215,160,265,199),fill=SKIN)
    return f
weapon('PFRKA0',fork(0)); weapon('PFRKB0',fork(-30))
def revolver(flash,dy):
    def f(d):
        if flash: d.polygon([(160,62),(172,92),(196,96),(172,108),(164,130),(150,106),(128,100),(150,90)],fill=(255,200,60,255))
        d.rectangle((151,104+dy,171,150+dy),fill=STEEL); d.ellipse((142,140+dy,180,174+dy),fill=(100,102,110,255))
        d.polygon([(148,168+dy),(178,168+dy),(196,199),(140,199)],fill=WOOD)
        d.ellipse((166,170+dy,214,215+dy),fill=SKIN)
    return f
weapon('PRVLA0',revolver(False,0)); weapon('PRVLB0',revolver(True,8))
im,d=canvas(96,96); d.ellipse((10,35,60,95),fill=SKIN)
for x in (14,26,38,50): d.line((x+6,50,x,8),fill=SKIN,width=9)
for x,y in ((20,14),(44,6),(70,24),(64,48)): d.line((x,y,x+18,y-6),fill=(180,255,220,255),width=2)
png('pk3/graphics/PMHAND.png',im)

# cultist
def cultist(pose):
    im,d=canvas(48,64)
    step={'A':-4,'B':4}.get(pose,0)
    d.rectangle((15+step,52,21+step,63),fill=DARK); d.rectangle((27-step,52,33-step,63),fill=DARK)
    d.polygon([(16,18),(32,18),(38,56),(10,56)],fill=ROBE)
    d.ellipse((15,2,33,22),fill=ROBE); d.ellipse((19,7,29,19),fill=DARK)
    d.point((22,12),fill=(255,220,60)); d.point((26,12),fill=(255,220,60))
    if pose in ('E','F'):
        d.rectangle((21,27,27,35),fill=STEEL)
        if pose=='F': d.ellipse((17,23,31,39),fill=(255,190,60,255))
    else: d.line((30,26,40,40),fill=STEEL,width=4)
    if pose=='G': d.ellipse((18,24,30,34),fill=(180,0,0,255))
    return im
for p in 'ABEFG': png(f'pk3/sprites/KULT{p}0.png',cultist(p),(24,63))
for i,p in enumerate('HIJ'):
    a=(30,65,90)[i]; r=cultist('G').rotate(a,expand=True,center=(24,60)); r=r.crop(r.getbbox())
    png(f'pk3/sprites/KULT{p}0.png',r,(r.width//2,r.height))
def splat(spread,n):
    im,d=canvas(96,48)
    for _ in range(n):
        x=random.gauss(48,spread); y=random.randint(30,46); s=random.randint(2,6)
        d.ellipse((x-s,y-s/2,x+s,y+s/2),fill=random.choice([(150,0,0,255),(100,0,0,255),ROBE,(190,170,150,255)]))
    return im
for p,s,n in (('K',6,40),('L',14,60),('M',20,70)): png(f'pk3/sprites/KULT{p}0.png',splat(s,n),(48,46))
im,d=canvas(16,16); d.line((2,8,14,8),fill=(190,255,225,255),width=2); d.ellipse((6,5,10,11),fill=(80,220,170,255))
png('pk3/sprites/NEDLA0.png',im,(8,8))
im,d=canvas(32,32)
for x in (8,16,24): d.line((x,2,x,14),fill=STEEL,width=2)
d.line((8,14,24,14),fill=STEEL,width=3); d.line((16,14,16,31),fill=WOOD,width=4)
png('pk3/sprites/THFKA0.png',im,(16,16))
im,d=canvas(24,18); d.rectangle((0,2,23,17),fill=(215,205,185)); d.rectangle((10,5,13,14),fill=(160,0,0)); d.rectangle((7,8,16,11),fill=(160,0,0))
png('pk3/sprites/PMHPA0.png',im,(12,17))
im,d=canvas(20,14); d.rectangle((0,4,19,13),fill=WOOD)
for x in range(2,18,4): d.rectangle((x,0,x+2,6),fill=(200,160,60))
png('pk3/sprites/PMAMA0.png',im,(10,13))

# ---------- sounds ----------
def snd(name,dur,freq,noisy,decay):
    r=22050; out=bytearray()
    for i in range(int(r*dur)):
        t=i/r; v=(1-noisy)*math.sin(2*math.pi*freq*t*(1-t))+noisy*random.uniform(-1,1)
        out+=struct.pack('<h',int(24000*v*math.exp(-decay*t)))
    f=wave.open(f'pk3/sounds/{name}.wav','wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(bytes(out)); f.close()
snd('pmshot',.45,90,.8,11); snd('pmstab',.2,200,.7,18); snd('pmcast',.35,900,.15,9)
snd('pmsee',.5,140,.25,5); snd('pmpain',.25,220,.3,10); snd('pmdie',.7,110,.35,4); snd('pmgib',.5,60,.85,8)
put('sndinfo.txt',''.join(f'pm/{n} sounds/pm{n}.wav\n' for n in 'shot stab cast see pain die gib'.split()))

# ---------- game code ----------
put('zscript.txt', r'''version "4.10"

class PMHermit : PlayerPawn
{
    Default
    {
        Health 90;
        Player.MaxHealth 90;
        Player.DisplayName "Pustelnik";
        Player.StartItem "PMPitchfork";
        Player.StartItem "PMRevolver";
        Player.StartItem "PMRounds", 24;
        Player.StartItem "PMMana", 80;
        Player.WeaponSlot 1, "PMPitchfork";
        Player.WeaponSlot 2, "PMRevolver";
    }
    States
    {
    Spawn: PLAY A -1; Stop;
    See: PLAY ABCD 4; Loop;
    Missile: PLAY E 12; Goto Spawn;
    Melee: PLAY F 6 Bright; Goto Missile;
    Pain: PLAY G 8 A_Pain; Goto Spawn;
    Death: PLAY HIJKLM 6; PLAY N -1; Stop;
    }
}

class PMRounds : Ammo
{
    Default { Inventory.Amount 8; Inventory.MaxAmount 60; Ammo.BackpackAmount 8; Ammo.BackpackMaxAmount 120; Inventory.PickupMessage "Naboje"; }
    States { Spawn: PMAM A -1; Stop; }
}
class PMMana : Ammo
{
    Default { Inventory.Amount 10; Inventory.MaxAmount 80; Ammo.BackpackAmount 10; Ammo.BackpackMaxAmount 160; }
    States { Spawn: TNT1 A -1; Stop; }
}
class PMMedkit : Health
{
    Default { Inventory.Amount 25; Inventory.PickupMessage "Apteczka"; }
    States { Spawn: PMHP A -1; Stop; }
}

class PMPitchfork : Weapon
{
    Default { Weapon.SlotNumber 1; Weapon.SelectionOrder 2000; +WEAPON.MELEEWEAPON; +WEAPON.NOALERT; Tag "Widly"; }
    States
    {
    Ready: PFRK A 1 A_WeaponReady; Loop;
    Select: PFRK A 1 A_Raise(12); Loop;
    Deselect: PFRK A 1 A_Lower(12); Loop;
    Fire:
        PFRK A 4;
        PFRK B 4 { A_StartSound("pm/stab", CHAN_WEAPON); A_CustomPunch(35, true, 0, "BulletPuff", 96); }
        PFRK B 4;
        PFRK A 6;
        Goto Ready;
    AltFire:
        PFRK B 5 { A_StartSound("pm/stab", CHAN_WEAPON); A_FireProjectile("PMThrownFork", 0, false); }
        TNT1 A 28;
        PFRK A 6;
        Goto Ready;
    Spawn: THFK A -1; Stop;
    }
}
class PMThrownFork : Actor
{
    Default { Projectile; Radius 8; Height 8; Speed 35; DamageFunction 80; DamageType "Fork"; SeeSound "pm/stab"; }
    States
    {
    Spawn: THFK A 1; Loop;
    Death: THFK A 20; Stop;
    }
}

class PMRevolver : Weapon
{
    Default
    {
        Weapon.SlotNumber 2; Weapon.SelectionOrder 500;
        Weapon.AmmoType1 "PMRounds"; Weapon.AmmoUse1 1; Weapon.AmmoGive1 0;
        Weapon.AmmoType2 "PMRounds"; Weapon.AmmoUse2 1;
        Tag "Rewolwer";
    }
    action void PM_Shot(double spread)
    {
        A_StartSound("pm/shot", CHAN_WEAPON);
        A_FireBullets(spread, spread * 0.6, -1, 24, "BulletPuff", FBF_USEAMMO | FBF_NORANDOM);
    }
    States
    {
    Ready: PRVL A 1 A_WeaponReady; Loop;
    Select: PRVL A 1 A_Raise(12); Loop;
    Deselect: PRVL A 1 A_Lower(12); Loop;
    Fire:
        PRVL B 4 Bright PM_Shot(1.5);
        PRVL A 12;
        Goto Ready;
    AltFire:
        PRVL B 3 Bright PM_Shot(7);
        PRVL A 3 A_JumpIfInventory("PMRounds", 1, 1);
        Goto Recover;
        PRVL B 3 Bright PM_Shot(7);
        PRVL A 3 A_JumpIfInventory("PMRounds", 1, 1);
        Goto Recover;
        PRVL B 3 Bright PM_Shot(7);
        PRVL A 3 A_JumpIfInventory("PMRounds", 1, 1);
        Goto Recover;
        PRVL B 3 Bright PM_Shot(7);
        PRVL A 3 A_JumpIfInventory("PMRounds", 1, 1);
        Goto Recover;
        PRVL B 3 Bright PM_Shot(7);
        PRVL A 3 A_JumpIfInventory("PMRounds", 1, 1);
        Goto Recover;
        PRVL B 3 Bright PM_Shot(7);
    Recover:
        PRVL A 24;
        Goto Ready;
    Spawn: PMAM A -1; Stop;
    }
}

class PMNeedle : Actor
{
    Default { Projectile; Radius 4; Height 4; Speed 40; DamageFunction 14; RenderStyle "Add"; +BRIGHT; }
    States
    {
    Spawn: NEDL A 1; Loop;
    Death: NEDL A 6; Stop;
    }
}

class PMCultist : Actor
{
    Default
    {
        Monster;
        +FLOORCLIP;
        Health 60; GibHealth 15; Radius 20; Height 56; Speed 8; PainChance 160;
        SeeSound "pm/see"; PainSound "pm/pain"; DeathSound "pm/die";
        Obituary "%o padl od kuli kultysty.";
    }
    States
    {
    Spawn: KULT AB 10 A_Look; Loop;
    See: KULT AABB 4 A_Chase; Loop;
    Missile:
        KULT E 14 A_FaceTarget;
        KULT F 5 Bright { A_StartSound("pm/shot", CHAN_WEAPON); A_CustomBulletAttack(7, 3, 1, random(1,3) * 3); }
        KULT E 12;
        Goto See;
    Pain: KULT G 3; KULT G 3 A_Pain; Goto See;
    Death:
        KULT H 6 A_Scream;
        KULT I 6 A_NoBlocking;
        KULT J -1 { if (random(0,1)) A_SpawnItemEx("PMMedkit"); else A_SpawnItemEx("PMRounds"); }
        Stop;
    XDeath:
        KULT K 5 A_StartSound("pm/gib");
        KULT L 5 A_NoBlocking;
        KULT M -1 A_SpawnItemEx("PMRounds");
        Stop;
    }
}

class PMHandler : EventHandler
{
    int nextCast[MAXPLAYERS];
    int handUntil[MAXPLAYERS];

    override void NetworkProcess(ConsoleEvent e)
    {
        if (e.Name != "pm_cast") return;
        let pl = players[e.Player].mo;
        if (!pl || pl.health <= 0 || level.time < nextCast[e.Player]) return;
        if (pl.CountInv("PMMana") < 4) return;
        pl.TakeInventory("PMMana", 4);
        for (int i = -1; i <= 1; i++) pl.SpawnPlayerMissile("PMNeedle", pl.angle + i * 3);
        pl.A_StartSound("pm/cast", CHAN_BODY);
        nextCast[e.Player] = level.time + 12;
        handUntil[e.Player] = level.time + 8;
    }

    // Kills refill mana; pitchfork kills refill the most.
    override void WorldThingDied(WorldEvent e)
    {
        if (!e.Thing || !e.Thing.bIsMonster || !e.Thing.target) return;
        let pl = PlayerPawn(e.Thing.target);
        if (!pl) return;
        bool melee = e.Inflictor && (e.Inflictor is "PMThrownFork" || (e.Inflictor == pl && pl.player.ReadyWeapon is "PMPitchfork"));
        pl.GiveInventory("PMMana", melee ? 20 : 5);
    }

    override void RenderOverlay(RenderEvent e)
    {
        let p = players[consoleplayer];
        if (!p.mo) return;
        if (level.time < handUntil[consoleplayer])
            Screen.DrawTexture(TexMan.CheckForTexture("graphics/PMHAND.png"), false, 20, 100,
                DTA_VirtualWidth, 320, DTA_VirtualHeight, 200, DTA_KeepRatio, false);
        String s = String.Format("HP %d   NABOJE %d   MANA %d", p.health, p.mo.CountInv("PMRounds"), p.mo.CountInv("PMMana"));
        Screen.DrawText(smallfont, Font.CR_GOLD, 8, 8, s, DTA_VirtualWidth, 320, DTA_VirtualHeight, 200, DTA_KeepRatio, false);
    }
}
''')
put('mapinfo.txt','''gameinfo
{
    PlayerClasses = "PMHermit"
    AddEventHandlers = "PMHandler"
}
DoomEdNums
{
    15000 = PMCultist
    15001 = PMMedkit
    15002 = PMRounds
}
clearepisodes
episode MAP01 { name = "Popielna Msza - prototyp" noskillmenu }
map MAP01 "Wagony"
{
    next = "MAP01"
    sky1 = "SKY1"
}
''')
put('keyconf.txt','''addkeysection "Popielna Msza" PopielnaMsza
addmenukey "Magia: Igly" pm_cast
alias pm_cast "netevent pm_cast"
defaultbind f pm_cast
''')

# ---------- map: three wagons built from rectangles ----------
rects=[]; sectors=[]
def sec(floor,ceil,light,kind):
    sectors.append(dict(floor=floor,ceil=ceil,light=light,kind=kind)); return len(sectors)-1
def rect(x1,y1,x2,y2,s): rects.append((x1,y1,x2,y2,s))
x=0
for n,light in enumerate((176,144,128)):
    rect(x,0,x+768,256,sec(0,128,light,'car'))
    for sx in (192,352,512):
        for y1,y2 in ((0,80),(176,256)):
            rect(x+sx,y1,x+sx+48,y2,sec(32,128,light,'seat'))
    x+=768
    if n<2:
        rect(x,80,x+32,176,sec(0,128,128,'link'))
        rect(x+32,80,x+48,176,sec(0,0,128,'door'))
        rect(x+48,80,x+80,176,sec(0,128,128,'link'))
        x+=80
END=x
xs=sorted({v for r in rects for v in (r[0],r[2])}); ys=sorted({v for r in rects for v in (r[1],r[3])})
def cell(i,j):
    if i<0 or j<0 or i>=len(xs)-1 or j>=len(ys)-1: return None
    cx=(xs[i]+xs[i+1])/2; cy=(ys[j]+ys[j+1])/2; hit=None
    for r in rects:
        if r[0]<cx<r[2] and r[1]<cy<r[3]: hit=r[4]
    return hit
verts=[]; vid={}; sides=[]; lines=[]
def v(p):
    if p not in vid: vid[p]=len(verts); verts.append(p)
    return vid[p]
def line(p1,p2,right,left):
    # right = sector on the right of p1->p2 (front side)
    if right is None or (left is not None and sectors[right]['kind']=='door'):
        p1,p2,right,left=p2,p1,left,right
    L=dict(v1=v(p1),v2=v(p2))
    if left is None:
        k=sectors[right]['kind']; vertical=p1[0]==p2[0]
        tex='PMWOOD'
        if k=='car' and not vertical: tex='PMWIND'
        if vertical and p1[0]==END: tex='PMEXIT'; L.update(special=243,playeruse=True)
        sides.append(dict(sector=right,texturemiddle=tex)); L.update(sidefront=len(sides)-1,blocking=True)
    else:
        kinds={sectors[right]['kind'],sectors[left]['kind']}
        tex='PMDOOR' if 'door' in kinds else ('PMSEAT' if 'seat' in kinds else 'PMWOOD')
        for s in (right,left): sides.append(dict(sector=s,texturetop=tex,texturebottom=tex))
        L.update(sidefront=len(sides)-2,sideback=len(sides)-1,twosided=True)
        if sectors[left]['kind']=='door':
            L.update(special=12,arg0=0,arg1=16,arg2=150,playeruse=True,monsteruse=True,repeatspecial=True)
    lines.append(L)
for j in range(len(ys)):
    for i in range(len(xs)-1):
        a,b=cell(i,j),cell(i,j-1)
        if a!=b: line((xs[i],ys[j]),(xs[i+1],ys[j]),b,a)
for i in range(len(xs)):
    for j in range(len(ys)-1):
        e,w_=cell(i,j),cell(i-1,j)
        if e!=w_: line((xs[i],ys[j]),(xs[i],ys[j+1]),e,w_)
things=[(64,128,1,0),(480,128,15000,180),(700,48,15000,180),(300,128,15002,0),
 (1100,128,15000,180),(1320,210,15000,180),(1500,60,15000,180),(900,40,15001,0),(1000,210,15002,0),
 (1900,128,15000,180),(2140,40,15000,180),(2140,216,15000,180),(2300,128,15000,180),(2350,60,15000,180),
 (1760,216,15001,0),(1760,40,15002,0)]
def block(name,d):
    f=lambda val: ('true' if val else 'false') if isinstance(val,bool) else (f'"{val}"' if isinstance(val,str) else str(val))
    return name+'{'+''.join(f'{k}={f(val)};' for k,val in d.items())+'}\n'
t='namespace="zdoom";\n'
for p in verts: t+=block('vertex',dict(x=float(p[0]),y=float(p[1])))
for s in sectors: t+=block('sector',dict(heightfloor=s['floor'],heightceiling=s['ceil'],texturefloor='PMSEAT' if s['kind']=='seat' else 'PMFLOOR',textureceiling='PMCEIL',lightlevel=s['light']))
for s in sides: t+=block('sidedef',s)
for L in lines: t+=block('linedef',L)
for X,Y,ty,a in things: t+=block('thing',dict(x=float(X),y=float(Y),type=ty,angle=a,skill1=True,skill2=True,skill3=True,skill4=True,skill5=True,single=True,coop=True,dm=True))
lumps=[('MAP01',b''),('TEXTMAP',t.encode()),('ENDMAP',b'')]
body=b''; dirb=b''
for n,data in lumps:
    dirb+=struct.pack('<ii8s',12+len(body),len(data),n.encode()); body+=data
open('pk3/maps/MAP01.wad','wb').write(struct.pack('<4sii',b'PWAD',len(lumps),12+len(body))+body+dirb)

# ---------- checks ----------
for si in range(len(sectors)):
    deg={}
    for L in lines:
        for key in ('sidefront','sideback'):
            if key in L and sides[L[key]]['sector']==si:
                for q in (L['v1'],L['v2']): deg[q]=deg.get(q,0)+1
    assert deg and all(n%2==0 for n in deg.values()), ('unclosed sector',si)
for X,Y,ty,a in things:
    assert any(r[0]+20<X<r[2]-20 and r[1]+20<Y<r[3]-20 for r in rects if sectors[r[4]]['kind']=='car'), ('thing outside',X,Y)
    assert not any(r[0]-20<X<r[2]+20 and r[1]-20<Y<r[3]+20 for r in rects if sectors[r[4]]['kind']=='seat'), ('thing in seat',X,Y)
print('map ok',len(sectors),'sectors',len(lines),'lines')

# ---------- package ----------
shutil.rmtree('out',ignore_errors=True); os.makedirs('out')
with zipfile.ZipFile('out/popielna_msza.pk3','w',zipfile.ZIP_DEFLATED) as z:
    for root,_,files in os.walk('pk3'):
        for f in files: z.write(os.path.join(root,f), os.path.relpath(os.path.join(root,f),'pk3'))
bat='@echo off\r\ncd /d "%~dp0"\r\nif not exist uzdoom.exe (echo Brak uzdoom.exe w tym folderze - zobacz INSTRUKCJA.txt & pause & exit /b)\r\nif not exist freedoom2.wad (echo Brak freedoom2.wad w tym folderze - zobacz INSTRUKCJA.txt & pause & exit /b)\r\nstart "" uzdoom.exe -iwad freedoom2.wad -file popielna_msza.pk3\r\n'
sh='''#!/bin/sh
# Bazzite / Linux, UZDoom z Flathub
SRC="$(cd "$(dirname "$0")" && pwd)"
DST="$HOME/.var/app/org.zdoom.UZDoom"
[ -f "$SRC/freedoom2.wad" ] || { echo "Brak freedoom2.wad obok skryptu"; exit 1; }
mkdir -p "$DST"
cp "$SRC/freedoom2.wad" "$SRC/popielna_msza.pk3" "$DST/"
exec flatpak run org.zdoom.UZDoom -iwad "$DST/freedoom2.wad" -file "$DST/popielna_msza.pk3"
'''
txt='''POPIELNA MSZA - prototyp 0.1

Potrzebne (darmowe, pobierz raz):
 1. UZDoom      https://github.com/UZDoom/UZDoom/releases
 2. Freedoom    https://freedoom.github.io/  (z paczki wez plik freedoom2.wad)

WINDOWS
 Rozpakuj UZDoom do tego folderu, dorzuc freedoom2.wad i uruchom START_WINDOWS.bat

ROG ALLY / BAZZITE (tryb pulpitu)
 1. Zainstaluj UZDoom ze sklepu Bazaar/Discover (Flathub).
 2. Wrzuc freedoom2.wad do tego folderu.
 3. W terminalu w tym folderze:  sh start_bazzite.sh
 4. Do trybu gry: w Steamie "Dodaj gre spoza Steam" i wybierz start_bazzite.sh
    (wczesniej: chmod +x start_bazzite.sh).

STEROWANIE
 Widly: 1 (LPM dzgniecie, PPM rzut)     Rewolwer: 2 (LPM strzal, PPM caly beben)
 Magia: F     Otwieranie drzwi i wyjscia: E
 Pad: Opcje > Dostosuj sterowanie > sekcja "Popielna Msza", przypisz "Magia: Igly"
 (np. pod lewy bumper), sprawdz tez atak alternatywny i uzycie.

CO ZGLOSIC PO TESTACH
 Czy gra sie uruchamia (i komunikat bledu, jesli nie), wygoda pada, plynnosc,
 czytelnosc napisow, ktora bron jest za slaba lub za mocna.
'''
with zipfile.ZipFile('out/Popielna_Msza_prototyp.zip','w',zipfile.ZIP_DEFLATED) as z:
    z.write('out/popielna_msza.pk3','popielna_msza.pk3')
    z.writestr('START_WINDOWS.bat',bat); z.writestr('start_bazzite.sh',sh); z.writestr('INSTRUKCJA.txt',txt)
