#!/usr/bin/env python3
"""Jana bahasa.js daripada alat/bahasa/bahasa.txt dan enjin.js: python3 alat/bahasa/bina.py"""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent; D = {}
for n, l in enumerate((A/'bahasa.txt').read_text(encoding='utf-8').split('\n'), 1):
    if '=>' not in l or l.startswith('# K'): continue
    a, b = l.split('=>', 1)
    assert a.count('#') == b.count('#') and a.count('{}') == b.count('{}'), (n, l)
    assert a not in D, ('berulang', n, a)
    D[a] = b
(A.parents[1]/'bahasa.js').write_text('const BHS_KAMUS=' + json.dumps(list(D.items()), ensure_ascii=False, separators=(',', ':')) + ';\n' + (A/'enjin.js').read_text(encoding='utf-8'), encoding='utf-8')
print('kamus', len(D))
