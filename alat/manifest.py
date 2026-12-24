# Jana version.json untuk folder game: python3 alat/manifest.py <folder>
# Menulis nombor versi dan bilangan skrip ke dalam index.html, kemudian hash (h) dan saiz bait (s) setiap fail.
import hashlib, json, os, re, sys, time
root = sys.argv[1]; files = []
SKIP_DIRS = {'.git', 'alat', '.github', 'app'}
SKIP_FILES = {'version.json', 'README.md', '.nojekyll'}
v = int(sys.argv[2]) if len(sys.argv) > 2 else int(time.strftime('%Y%m%d%H%M'))
ix = os.path.join(root, 'index.html'); t = open(ix, encoding='utf-8').read()
if '<meta name="versi"' in t:
    t = re.sub(r'(<meta name="versi" content=")\d+', lambda m: m[1] + str(v), t)
    t = re.sub(r'(id="muatan" data-n=")\d+', lambda m: m[1] + str(len(re.findall(r'<script src=', t)) - 2), t)  # tolak bahasa.js dan muatan.js
    open(ix, 'w', encoding='utf-8').write(t)
for d, dirs, fs in os.walk(root):
    dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith('.')]
    for n in sorted(fs):
        if n in SKIP_FILES or n.startswith('.'): continue
        b = open(os.path.join(d, n), 'rb').read()
        files.append({'p': os.path.relpath(os.path.join(d, n), root).replace(os.sep, '/'), 'h': hashlib.sha256(b).hexdigest(), 's': len(b)})
files.sort(key=lambda f: f['p'])
json.dump({'v': v, 'files': files}, open(os.path.join(root, 'version.json'), 'w'), separators=(',', ':'))
print('versi', v, len(files), 'fail')
