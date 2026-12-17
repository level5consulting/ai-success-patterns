#!/usr/bin/env python3
"""Build the HubSpot pack zips from the site files and compare them with the last swapped build.
Usage: python3 ops/tools/build_packs.py <site_root> <out_dir> [<last_swapped_dir>]
Writes all 8 zips (starter and library x Claude, ChatGPT, Gemini, Copilot) and prints, per pack, which files
were added, changed or removed since the last swap. Also checks every per-skill zip against its source file.
Every entry sits inside a folder named like the pack, the same layout as the builds Greg swapped on Dec 14."""
import io, os, sys, zipfile

root, out = sys.argv[1:3]
last = sys.argv[3] if len(sys.argv) > 3 else None
TOOLS = [('claude', 'Claude'), ('chatgpt', 'ChatGPT'), ('gemini', 'Gemini'), ('copilot', 'Copilot')]
os.makedirs(out, exist_ok=True)
bad = 0


def contents(data):
    with zipfile.ZipFile(data) as z:
        return {n: z.read(n) for n in z.namelist() if not n.endswith('/')}


for pack, label in (('starter', 'Starter'), ('library', 'Library')):
    for tool, tname in TOOLS:
        src = os.path.join(root, 'starter-packs', pack, tool)
        name = f'AI-Success-Patterns-{label}-Pack-{tname}'
        files = {}
        for d, _, fs in os.walk(src):
            for f in fs:
                p = os.path.join(d, f)
                files[os.path.relpath(p, src).replace(os.sep, '/')] = open(p, 'rb').read()
        skills = {p.split('/')[-2]: b for p, b in files.items() if p.endswith('/SKILL.md')}
        for p, b in files.items():
            if p.endswith('.zip'):
                s = os.path.basename(p)[:-4]
                inner = [v for k, v in contents(io.BytesIO(b)).items() if k.endswith('SKILL.md')]
                if inner != [skills.get(s)]:
                    bad += 1
                    print('  STALE per-skill zip:', pack, tool, p)
        zpath = os.path.join(out, name + '.zip')
        with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
            for p in sorted(files, key=lambda p: (p != 'README.md', p)):
                z.writestr(f'{name}/{p}', files[p])
        new = contents(zpath)
        msg = ''
        if last:
            old = contents(os.path.join(last, name + '.zip'))
            # nested zips carry timestamps, so compare them by what is inside
            norm = lambda n, b: {k: v for k, v in contents(io.BytesIO(b)).items()} if n.endswith('.zip') else b
            add = sorted(set(new) - set(old))
            rem = sorted(set(old) - set(new))
            chg = sorted(n for n in set(new) & set(old) if norm(n, new[n]) != norm(n, old[n]))
            short = lambda l: [n.split('/', 1)[1] for n in l]
            msg = 'no change' if not (add or rem or chg) else f'CHANGED added={short(add)} changed={short(chg)} removed={short(rem)}'
        print(f'{name}: {len(skills)} skills - {msg}')
sys.exit(1 if bad else 0)
