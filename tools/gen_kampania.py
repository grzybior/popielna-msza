# Generuje scenariusze CI "kampania_<Klasa>": przejście całej gry przez prawdziwe wyjścia z poziomów.
# Wymaga wcześniejszego `python3 build.py` (tworzy tmp_mapdata.json).
import json
D = json.load(open('tmp_mapdata.json'))
BOSS = {'MAP01': 'c', 'MAP02': 'c', 'MAP04': 'g', 'MAP05': 'r', 'MAP06': 'z', 'MAP07': 'y', 'MAP08': 'j', 'MAP09': 'o', 'MAP10': 'b', 'MAP11': 'x'}
CODE = {'c': 2, 'g': 5, 'r': 6, 'z': 8, 'y': 14, 'j': 15, 'o': 17, 'b': 13, 'x': 18}
ORDER = ['MAP01', 'MAP02', 'MAP04', 'MAP05', 'MAP06', 'MAP07', 'MAP08', 'MAP09', 'MAP10', 'MAP11']
def cmds(name):
    d = D[name]; th = d['things']
    trigs = {t[5][0]: t for t in th if t[2] == 15013}
    spot = [t for t in th if t[2] == 15012 and t[5][1] == CODE[BOSS[name]] and t[5][0] in trigs][0]
    tr = trigs[spot[5][0]]
    ex = d['exit']
    c = [f'echo KAMP_START {name}', 'wait 45'] + ['netevent pm_next', 'wait 6'] * 5 + ['wait 20', 'screenshot']
    # przejście obok kilku zasadzek: wejście w każdy wyzwalacz (poza bossem) z krótkim oczekiwaniem
    others = [t for t in trigs.values() if t is not tr][:6]
    for t in others: c += [f'warp {t[0]} {t[1]}', 'wait 25']
    c += [f'warp {tr[0]} {tr[1]}', 'wait 110', 'screenshot', 'kill monsters', 'wait 70',
          f'echo KAMP_BOSS_DOWN {name}', f'warp {ex[0]-120} {ex[1]}', 'wait 10', 'netevent pm_dbg_east', 'wait 5', '+forward', 'wait 110', '-forward',
          'wait 40', 'screenshot', 'netevent pm_next', 'wait 12', 'screenshot']
    for i in (0, 2, 4, 1, 3, 0, 2): c += [f'netevent pm_upg {i}', 'wait 10']
    c += ['wait 20', f'echo KAMP_DONE {name}']
    return c
import os
R = '/home/runner/work/popielna-msza/popielna-msza/ci/seg'
os.makedirs('ci/seg', exist_ok=True)
for k, n in enumerate(ORDER):
    c = cmds(n)
    nxt = f'exec {R}/{ORDER[k+1]}.cfg' if k + 1 < len(ORDER) else f'exec {R}/END.cfg'
    open(f'ci/seg/{n}.cfg', 'w').write('; '.join(c + [nxt]) + '\n')
end = ['echo KAMP_END', 'wait 40'] + ['netevent pm_next', 'wait 8', 'screenshot'] * 3 + ['quit']
open('ci/seg/END.cfg', 'w').write('; '.join(end) + '\n')
for cls in ('Weteran', 'Wiedzma', 'Ksiadz', 'Pustelnik'):
    open(f'ci/scen/kampania_{cls}.cfg', 'w').write(f'god; notarget; wait 600; exec {R}/{ORDER[0]}.cfg\n')
