"""Generuje ci/scen/sekrety_<Klasa>.cfg: dla kazdej mapy wchodzi we wszystkie tajne drzwi (stoi 40 jedn. przed, uzywa, idzie naprzod)
i drukuje liczniki (PMSTAT). Dane z tmp_mapdata.json (po build.py)."""
import json
D = json.load(open('tmp_mapdata.json'))
maps = sorted(k for k in D if D[k].get('sdoors'))
for cls in ('Weteran',):
    for mp in maps:
        c = ['wait 350'] + ['netevent pm_next', 'wait 6'] * 5 + ['wait 20', 'netevent pm_dbg_god', 'wait 5', 'netevent pm_dbg_stat']
        for x, y, a in D[mp]['sdoors']:
            c += [f'warp {x} {y}', f'netevent pm_dbg_ang {a}', 'wait 10', 'screenshot', '+use', 'wait 4', '-use', 'wait 50', 'screenshot', '+forward', 'wait 55', '-forward', 'wait 8']
        c += ['netevent pm_dbg_stat', 'echo ---']
        for x, y in D[mp]['ssec']: c += [f'warp {x} {y}', 'wait 12']
        c += ['wait 5', 'netevent pm_dbg_stat', 'wait 10', 'quit']
        open(f'ci/scen/sekrety_{cls}_{mp}.cfg', 'w').write('; '.join(c) + '\n')
print(maps, {m: (len(D[m]['sdoors']), D[m]['nsec']) for m in maps})
