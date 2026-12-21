# Jana version.json untuk folder game: python3 alat/manifest.py <folder>
import hashlib, json, os, sys, time
root = sys.argv[1]; files = []
SKIP_DIRS = {'.git', 'alat', '.github', 'app'}
SKIP_FILES = {'version.json', 'README.md', '.nojekyll'}
for d, dirs, fs in os.walk(root):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith('.')]
    for n in sorted(fs):
        if n in SKIP_FILES or n.startswith('.'): continue
        p = os.path.relpath(os.path.join(d, n), root).replace(os.sep, '/')
        files.append({'p': p, 'h': hashlib.sha256(open(os.path.join(d, n), 'rb').read()).hexdigest()})
files.sort(key=lambda f: f['p'])
v = int(time.strftime('%Y%m%d%H%M'))
json.dump({'v': v, 'files': files}, open(os.path.join(root, 'version.json'), 'w'), separators=(',', ':'))
print('versi', v, len(files), 'fail')
