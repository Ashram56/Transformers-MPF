#!/usr/bin/env python3
"""Writes a copy of code/tf_decompiled.c with the Iron Man body-match names (rom_data/function_names_ironman.csv, inferred: exact body match, name borrowed)
in place of FUN_xxxxxxxx / thunk_FUN_xxxxxxxx. A name used at several addresses gets its address as a suffix. Usage: apply_names.py OUT.c"""
import csv, re, sys, os, collections
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
rows = list(csv.DictReader(open(os.path.join(root, 'rom_data/function_names_ironman.csv'))))
cnt = collections.Counter(r['name'] for r in rows)
names = {r['address'].lstrip('0').zfill(8): (r['name'] if cnt[r['name']] == 1 else '%s_%s' % (r['name'], r['address'].lstrip('0').zfill(8))) for r in rows}
s = open(os.path.join(root, 'code/tf_decompiled.c')).read(); n = [0]
def rep(m):
    a = m.group(2).lower()
    if a in names: n[0] += 1; return names[a]
    return m.group(0)
open(sys.argv[1], 'w').write(re.sub(r'\b(FUN_|thunk_FUN_)([0-9a-f]{8})\b', rep, s)); print(n[0], 'renamed references')
