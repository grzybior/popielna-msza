"""Dopisuje przy kazdym prompcie status: ZREALIZOWANE (plik jest w repozytorium) albo BRAK.
Uruchom z katalogu glownego repozytorium: python3 tools/status.py"""
import os, re
def stems(dirs, exts):
    s = set()
    for d in dirs:
        if os.path.isdir(d):
            for f in os.listdir(d):
                b, e = os.path.splitext(f)
                if e.lower() in exts: s.add(b)
    return s
jobs = [('art/PROMPTY.md', stems(['art'], ('.png', '.jpg', '.jpeg'))),
        ('dzwieki/PROMPTY_DZWIEKI.md', stems(['dzwieki', 'art'], ('.wav', '.ogg', '.mp3', '.flac')))]
for path, have in jobs:
    if not os.path.exists(path): continue
    lines = [l for l in open(path, encoding='utf-8').read().split('\n') if not l.startswith('<!--status') and not l.startswith('**Status:') and not l.startswith('> Stan prac')]
    out, done, total, missing = [], 0, 0, []
    for l in lines:
        out.append(l)
        m = re.match(r'#{2,3} \d+\. ([\w\-]+)(\.\w+)?\s*$', l)
        if m:
            total += 1; ok = m.group(1) in have; done += ok
            if not ok: missing.append(m.group(1))
            out.append(''); out.append('**Status: ZREALIZOWANE**' if ok else '**Status: BRAK**')
    txt = '\n'.join(out)
    head = f'> Stan prac: zrealizowane {done} z {total}. Brakuje: ' + (', '.join(missing) if missing else 'nic') + '\n'
    i = txt.index('\n') + 1
    txt = txt[:i] + '\n' + head + txt[i:]
    open(path, 'w', encoding='utf-8').write(re.sub(r'\n{4,}', '\n\n\n', txt))
    print(path, done, '/', total, 'brak:', missing)
