"""Generuje ci/scen/sekrety_<Klasa>.cfg: dla kazdej mapy wchodzi we wszystkie tajne drzwi (stoi 40 jedn. przed, uzywa, idzie naprzod)
i drukuje liczniki (PMSTAT). Dane z tmp_mapdata.json (po build.py)."""
import json
D = json.load(open('tmp_mapdata.json'))
maps = sorted(k for k in D if D[k].get('sdoors'))
for cls in ('Weteran', 'Wiedzma', 'Ksiadz', 'Pustelnik'):
    c = ['wait 300']
    for mp in maps:
        c += [f'map {mp}', 'wait 60'] + ['netevent pm_next', 'wait 6'] * 5 + ['wait 20', 'netevent pm_dbg_god', 'wait 5', 'netevent pm_dbg_stat']
        for x, y, a in D[mp]['sdoors']:
            c += [f'warp {x} {y}', f'netevent pm_dbg_ang {a}', 'wait 10', '+use', 'wait 4', '-use', 'wait 50', '+forward', 'wait 55', '-forward', 'wait 8']
        c += ['netevent pm_dbg_stat', f'echo SDOORS {mp} {len(D[mp]["sdoors"])} NSEC {D[mp]["nsec"]}']
    c += ['quit']
    open(f'ci/scen/sekrety_{cls}.cfg', 'w').write('; '.join(c) + '\n')
print(maps, {m: (len(D[m]['sdoors']), D[m]['nsec']) for m in maps})
