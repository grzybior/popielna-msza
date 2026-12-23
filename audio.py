# Generowanie muzyki i dźwięków otoczenia (numpy). Wszystko pętli się bez szwu.
import numpy as np, subprocess, wave, os
SR = 22050
rng = np.random.default_rng(1928)

def norm(x, peak=0.8): return x / (np.abs(x).max() + 1e-9) * peak
def tvec(T): return np.arange(int(SR*T)) / SR
def fnoise(T, lo, hi, seed=0, soft=0.3):
    """Szum pasmowy generowany w dziedzinie częstotliwości, więc cyklicznie zszyty."""
    r = np.random.default_rng(seed); n = int(SR*T)
    spec = (r.normal(size=n//2+1) + 1j*r.normal(size=n//2+1))
    f = np.fft.rfftfreq(n, 1/SR)
    mask = np.clip((f-lo)/(lo*soft+1), 0, 1) * np.clip((hi-f)/(hi*soft+1), 0, 1)
    return norm(np.fft.irfft(spec*mask, n), 1.0)
def lfo(t, T, cycles, phase=0): return 0.5 + 0.5*np.sin(2*np.pi*cycles*t/T + phase)
def add(buf, snd, t0):                       # dodanie zdarzenia z zawinięciem na końcu pętli
    i = int(t0*SR) % len(buf); n = len(snd); j = np.arange(n)
    np.add.at(buf, (i + j) % len(buf), snd)
def bell(freq, dur=6.0, amp=1.0):
    t = np.arange(int(SR*dur))/SR; y = 0
    for k, (m, d, a) in enumerate(((1, 1.0, 1), (2.0, .8, .6), (2.76, .6, .5), (5.4, .35, .3), (8.93, .2, .2))):
        y = y + a*np.sin(2*np.pi*freq*m*t)*np.exp(-t*(1.2/(dur*d)*3))
    return y*amp*np.minimum(t*200, 1)
def pad(t, freqs, vib=0.3, amps=None, T=60):
    y = 0
    for i, f in enumerate(freqs):
        for det in (-0.4, 0, 0.5):
            y = y + (amps[i] if amps else 1)*np.sin(2*np.pi*(f+det)*t + 0.6*np.sin(2*np.pi*round(vib*T)/T*t + i))
    return y
def saw(t, f, harm=12, amp=1.0):
    return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1, harm+1))*amp
def lowpass(x, fc):
    n = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1/SR)
    return np.fft.irfft(X/(1+(f/fc)**4), n)
def burst(dur, lo, hi, decay, seed=0):
    t = np.arange(int(SR*dur))/SR; return fnoise(dur, lo, hi, seed)*np.exp(-t*decay)
def midi(n): return 440*2**((n-69)/12)

def track(name, T, builder):
    t = tvec(T); y = builder(t, T)
    y = norm(y, 0.75)
    pcm = (y*32767).astype(np.int16)
    wavp = f'pk3/music/{name}.wav'
    w = wave.open(wavp, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wavp, '-c:a', 'libvorbis', '-q:a', '3', f'pk3/music/{name}.ogg'], check=True)
    os.remove(wavp)

def pociag(t, T):                                     # stukot kół, ciężki dron, rzadki dzwon
    y = 0.5*pad(t, [midi(33), midi(40), midi(45)], T=T) + 0.25*pad(t, [midi(52), midi(58)], 0.2, T=T)*lfo(t, T, 3)
    y = lowpass(y, 900)
    rumble = lowpass(fnoise(T, 30, 220, 3), 240)*(0.7+0.3*lfo(t, T, 5))
    clack = np.zeros_like(t)
    for k in range(int(T/0.75)):
        add(clack, burst(0.09, 600, 3500, 55, k)*1.0, k*0.75); add(clack, burst(0.09, 500, 3000, 60, k+999)*0.7, k*0.75+0.19)
    for i, (tt, n) in enumerate(((7, 57), (31, 54), (50, 52))): add(y, bell(midi(n), 8, 0.9)*0.5, tt)
    return y*0.9 + rumble*0.55 + clack*0.22
def stacja(t, T):                                     # wiatr, pusty peron, pozytywka
    wind = fnoise(T, 150, 1100, 5)*(0.4+0.6*lfo(t, T, 4)) + fnoise(T, 400, 1800, 6)*0.25*lfo(t, T, 7, 1)
    y = lowpass(0.45*pad(t, [midi(38), midi(45), midi(50), midi(53)], T=T), 700)
    box = np.zeros_like(t); notes = [74, 72, 69, 65, 69, 72, 74, 77, 76, 72, 69, 64]
    for i in range(24):
        add(box, bell(midi(notes[i % len(notes)] + (12 if i % 7 == 3 else 0)), 3.5, 0.5)*0.25, 2 + i*2.45)
    return y + wind*0.6 + box*0.45
def cmentarz(t, T):                                   # zimny chór, mgła, głęboki dzwon
    voc = 0
    for f in (midi(45), midi(48), midi(52), midi(57)):
        s = saw(t + 0.0007*np.sin(2*np.pi*5*t), f, 14)
        voc = voc + lowpass(s, 750)*lfo(t, T, 2 + int(f) % 3, f)
    fog = fnoise(T, 120, 700, 8)*(0.35+0.65*lfo(t, T, 3))
    y = 0.45*voc + 0.7*fog
    for i in range(4): add(y, bell(midi(33 + (i % 2)*3), 12, 1.4), 4 + i*15)
    y += 0.12*lowpass(pad(t, [midi(69), midi(72)], 0.15, T=T), 1800)*lfo(t, T, 4, 2)
    return y
def dom(t, T):                                        # organy, skrzypienie, tykanie zegara
    organ = 0
    for n in (36, 43, 48, 51, 55):                     # c-moll z dodaną kwintą
        for det in (-0.5, 0.4):
            organ = organ + sum(np.sin(2*np.pi*(midi(n)+det)*k*t)/(k**1.2) for k in range(1, 9))
    organ = lowpass(organ, 1400)*(0.7 + 0.3*lfo(t, T, 4))
    creak = np.zeros_like(t)
    for i in range(5):
        a = fnoise(1.6, 250+60*i, 700+90*i, 20+i)*np.sin(np.pi*np.arange(int(SR*1.6))/(SR*1.6))*lfo(np.arange(int(SR*1.6))/SR, 1.6, 9)
        add(creak, a, 6 + i*11.3)
    tick = np.zeros_like(t)
    for k in range(int(T)): add(tick, burst(0.04, 1200, 4000, 120, k)*(1 if k % 2 else 0.6), k)
    return organ*0.12 + creak*0.35 + tick*0.12 + fnoise(T, 60, 300, 9)*0.25
def boss(t, T):                                       # bębny i niski blach, stale narasta
    y = lowpass(saw(t, midi(31), 10)*(0.6+0.4*lfo(t, T, 15)) + saw(t, midi(31)*1.0595, 10)*0.4, 700)
    dr = np.zeros_like(t); step = 0.6
    for k in range(int(T/step)):
        a = 1.0 if k % 4 == 0 else (0.7 if k % 4 == 2 else 0.35)
        d = np.arange(int(SR*0.4))/SR; add(dr, np.sin(2*np.pi*(60+90*np.exp(-d*30))*d)*np.exp(-d*9)*a, k*step)
        if k % 2: add(dr, burst(0.15, 800, 5000, 25, k)*0.35, k*step+0.3)
    stab = np.zeros_like(t)
    for i in range(6): add(stab, lowpass(saw(np.arange(int(SR*2.2))/SR, midi(52+(i%3)*1), 10)*np.exp(-np.arange(int(SR*2.2))/SR*2.2), 1600)*0.45, 4 + i*9.6)
    return y*0.55 + dr*0.9 + stab*0.5 + fnoise(T, 80, 500, 12)*0.2

def sfx(name, y):
    y = norm(y, 0.85); pcm = (y*32767).astype(np.int16)
    w = wave.open(f'pk3/sounds/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
def envl(n, a, r): e = np.ones(n); i = int(a*n); j = int(r*n); e[:i] = np.linspace(0, 1, i); e[n-j:] = np.linspace(1, 0, j); return e

os.makedirs('pk3/music', exist_ok=True)
for nm, T, fn in (('pociag', 60, pociag), ('stacja', 64, stacja), ('cmentarz', 60, cmentarz), ('dom', 60, dom), ('boss', 60, boss), ('mokradla', 60, cmentarz), ('rynek', 60, stacja), ('szpital', 60, dom), ('katakumby', 60, cmentarz), ('katedra', 60, cmentarz), ('msza', 60, boss)):
    track('mus_'+nm, T, fn)

def one(dur): return np.arange(int(SR*dur))/SR
t = one(5); sfx('amb_wind', fnoise(5, 120, 1400, 31)*envl(len(t), .4, .5)*(0.6+0.4*np.sin(2*np.pi*0.7*t)))
t = one(1.8); sfx('amb_creak', lowpass(saw(t, 140+90*np.sin(np.pi*t/1.8)**2, 20), 2200)*np.sin(np.pi*t/1.8)**0.6*(0.6+0.4*np.sign(np.sin(2*np.pi*23*t))) + 0.4*fnoise(1.8, 400, 900, 5)*np.sin(np.pi*t/1.8))
sfx('amb_bell', bell(midi(40), 7, 1)*0.9)
t = one(3); sfx('amb_groan', lowpass(saw(t, 70+25*np.sin(2*np.pi*0.5*t), 18)*(0.7+0.3*np.sin(2*np.pi*6*t)), 700)*envl(len(t), .35, .5))
t = one(0.8); k = np.zeros_like(t)
for i, tt in enumerate((0.02, 0.28, 0.5)): add(k, burst(0.14, 80, 900, 30, i)*1.0, tt)
sfx('amb_knock', k)
t = one(0.7); sfx('amb_drip', np.sin(2*np.pi*(1100+900*np.exp(-t*40))*t)*np.exp(-t*28)*(t < 0.3))
t = one(3.4); wh = fnoise(3.4, 800, 4500, 41)*(0.5+0.5*np.sin(2*np.pi*3.1*t))**2; sfx('amb_whisper', wh*envl(len(t), .3, .5))
t = one(2.4); ch = np.zeros_like(t)
for i, tt in enumerate((0.0, 0.31, 0.52, 1.1, 1.38)): add(ch, bell(1900+300*(i % 3), 0.6, 0.6)*0.6, tt); add(ch, burst(0.12, 2500, 9000, 40, i)*0.6, tt)
sfx('amb_chains', ch)
t = one(2.2); sfx('amb_crow', lowpass(saw(t, 520-140*t/2.2, 16)*np.exp(-((t-0.3)/0.25)**2) + saw(t, 480-100*t/2.2, 16)*np.exp(-((t-1.1)/0.3)**2), 3000)*0.6 + 0.0)
open('pk3/sndinfo.txt', 'a').write(''.join(f'pm/{n} sounds/{n}.wav\n' for n in 'amb_wind amb_creak amb_bell amb_groan amb_knock amb_drip amb_whisper amb_chains amb_crow'.split()))

# ---------- własne dźwięki z folderu dzwieki/ (lub art/) nadpisują syntezowane ----------
def find_snd(name):
    for d in ('dzwieki', 'art'):
        for e in ('.wav', '.ogg', '.mp3', '.flac'):
            if os.path.exists(f'{d}/{name}{e}'): return f'{d}/{name}{e}'
    return None
def conv(src, dst, music, rms_db=None):
    if music: cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vn', '-map', '0:a:0', '-ar', '44100', '-ac', '2', '-af', 'loudnorm=I=-23:TP=-2', '-c:a', 'libvorbis', '-q:a', '4', dst]
    else:
        tmp = dst + '.tmp.wav'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-ac', '1', '-ar', '44100', '-af', 'silenceremove=start_periods=1:start_threshold=-50dB', '-c:a', 'pcm_s16le', tmp], check=True)
        w = wave.open(tmp, 'rb'); raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float); w.close(); os.remove(tmp)
        if len(raw) == 0: raise SystemExit('pusty dzwiek: ' + src)
        pk = max(1, np.abs(raw).max())
        g = 0.9 * 32767 / pk
        if rms_db is not None:                       # ambienty: celujemy w stałą głośność RMS, ale bez przesterowania
            act = raw[np.abs(raw) > pk * 0.02]; rms = np.sqrt(np.mean(act.astype(float) ** 2)) if len(act) else pk
            g = min(g, 10 ** (rms_db / 20) * 32767 / max(1, rms))
        raw = raw * g
        w = wave.open(dst, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes(raw.astype(np.int16).tobytes()); w.close(); return
    subprocess.run(cmd, check=True)
# (plik użytkownika, id w grze, id zapasowe gdy brak pliku)
SND = [('strzal_rewolwer', 'shot_revolver', 'shot'), ('strzal_obrzyn', 'shot_shotgun', 'shot'), ('strzal_samopal', 'shot_blunder', 'shot'),
       ('strzal_tommy', 'shot_tommy', 'shot'), ('strzal_wrog', 'shot_enemy', 'shot'), ('wybuch_dynamit', 'boom', 'gib'), ('gwizdek_zawiadowcy', 'whistle', 'amb_bell')]
FIX = [('cios_biala', 'pmstab'), ('magia_czar', 'pmcast'), ('dzwon_kaplicy', 'pmbell'), ('wrog_alarm', 'pmsee'), ('wrog_bol', 'pmpain'), ('wrog_smierc', 'pmdie'), ('rozczlonkowanie', 'pmgib'),
       ('amb_wiatr', 'amb_wind'), ('amb_skrzypienie', 'amb_creak'), ('amb_dzwon', 'amb_bell'), ('amb_jek', 'amb_groan'), ('amb_pukanie', 'amb_knock'),
       ('amb_kapanie', 'amb_drip'), ('amb_szepty', 'amb_whisper'), ('amb_lancuchy', 'amb_chains'), ('amb_wrona', 'amb_crow')]
MUS = [('muzyka_pociag', 'pociag'), ('muzyka_stacja', 'stacja'), ('muzyka_cmentarz', 'cmentarz'), ('muzyka_dom', 'dom'), ('muzyka_mokradla', 'mokradla'), ('muzyka_rynek', 'rynek'), ('muzyka_szpital', 'szpital'), ('muzyka_katakumby', 'katakumby'), ('muzyka_katedra', 'katedra'), ('muzyka_msza', 'msza'), ('muzyka_boss', 'boss')]
# poziom RMS (dBFS) ambientów: tło ma być cichsze niż strzały i głosy
AMBDB = {'amb_wind': -28, 'amb_creak': -26, 'amb_bell': -24, 'amb_groan': -26, 'amb_knock': -22, 'amb_drip': -26, 'amb_whisper': -30, 'amb_chains': -26, 'amb_crow': -28}
used = []
for fn, gid in FIX:
    p = find_snd(fn)
    if p: conv(p, f'pk3/sounds/{gid}.wav', False, AMBDB.get(gid)); used.append(fn)
sl = ''
for fn, gid, fb in SND:
    p = find_snd(fn)
    if p: conv(p, f'pk3/sounds/{gid}.wav', False); sl += f'pm/{gid} sounds/{gid}.wav\n'; used.append(fn)
    else: sl += f'$alias pm/{gid} pm/{fb}\n'
open('pk3/sndinfo.txt', 'a').write(sl)
# dopóki brak własnego utworu, poziom dostaje najbardziej pasujący opisem z już wgranych
MUS_FALLBACK = {'muzyka_rynek': 'muzyka_stacja', 'muzyka_katakumby': 'muzyka_mokradla', 'muzyka_katedra': 'muzyka_cmentarz', 'muzyka_msza': 'muzyka_boss'}
for fn, gid in MUS:
    p = find_snd(fn) or (find_snd(MUS_FALLBACK[fn]) if fn in MUS_FALLBACK else None)
    if p: conv(p, f'pk3/music/mus_{gid}.ogg', True); used.append(fn)
print('wlasne dzwieki:', used)
print('audio ok', sorted(os.listdir('pk3/music')))
