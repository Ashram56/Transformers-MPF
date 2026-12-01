#!/usr/bin/env python3
"""Per-mode functional diagrams of Transformers Pro 1.80 from the decompile (rom/code/tf_decompiled.c): one ROM address per node, every edge a call found in the
caller's body (tag code). Roots of a mode = the functions that contain the ROM addresses its spec (rom/rules/modes/<mode>.md) cites; the diagram follows calls
2 levels down (named callees always, anonymous ones capped at 8 per function) and marks each root (bold). The mode's rules text is not repeated: it stays in the spec.
Output: docs/flow/mode_<mode>.mmd / .md and rom/rom_data/flow/mode_<mode>.csv; appended index in docs/functional_diagram.md (section "Per mode").
Usage (repository root): python3 rom/tools/gen_flow_modes.py"""
import re, os, glob, csv, collections, bisect
TXT = open('rom/code/tf_decompiled.c', errors='replace').read()
parts = re.split(r'^// ==== ([0-9a-f]{8}) (\S+)\n', TXT, flags=re.M)
F = {}; starts = []
for k in range(1, len(parts), 3): F[parts[k + 1]] = (parts[k], parts[k + 2]); starts.append((int(parts[k], 16), parts[k + 1]))
starts.sort(); keys = [s[0] for s in starts]
def owner(addr):
    i = bisect.bisect_right(keys, addr) - 1
    return starts[i][1] if i >= 0 else None
CALLS = collections.defaultdict(list)
for n, (a, b) in F.items():
    for m in re.finditer(r'\b([A-Za-z_][A-Za-z_0-9]*)\(', b):
        c = m.group(1)
        if c in F and c != n and c not in CALLS[n]: CALLS[n].append(c)
GEN = ('FUN_', 'thunk')
REVIEW = {}   # names read from the Transformers code (rom/rom_data/function_names_review.csv, role + evidence in the row): shown instead of the Tron-derived or generic name
for r in csv.reader(open('rom/rom_data/function_names_review.csv')):
    if r and len(r[0]) == 8 and r[0] != 'address': REVIEW[r[0]] = r[1]
def label(n):
    nm = REVIEW.get(F[n][0], n if not n.startswith(GEN) else 'sub_' + F[n][0])
    return '%s\\n0x%s' % (nm.replace('"', ''), F[n][0])
def nid(n): return 'n' + F[n][0]
os.makedirs('docs/flow', exist_ok=True); os.makedirs('rom/rom_data/flow', exist_ok=True)
idx = []
for spec in sorted(glob.glob('rom/rules/modes/*.md')):
    mode = os.path.basename(spec)[:-3]
    addrs = {int(a, 16) for a in re.findall(r'0x(0[0-9a-f]{7})', open(spec).read())}
    roots = []
    for a in sorted(addrs):
        o = owner(a)
        if o and F[o][0] and int(F[o][0], 16) <= a and o not in roots: roots.append(o)
    nodes = list(roots); edges = []; frontier = list(roots)
    for depth in range(1):
        nxt = []
        for r in frontier:
            g = 0
            for c in CALLS[r]:
                if c.startswith(GEN):
                    if g >= 3: continue
                    g += 1
                if c not in nodes:
                    if len(nodes) >= 150: continue
                    nodes.append(c); nxt.append(c)
                if (r, c) not in edges: edges.append((r, c))
        frontier = nxt
    mm = ['flowchart LR']
    for n in nodes:
        mm.append('  %s["%s"]:::%s' % (nid(n), label(n), 'root' if n in roots else ('gen' if n.startswith(GEN) else 'named')))
    for a, b in edges: mm.append('  %s --> %s' % (nid(a), nid(b)))
    mm += ['  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px', '  classDef named fill:#d6e9ff,stroke:#336', '  classDef gen fill:#eee,stroke:#999']
    open('docs/flow/mode_%s.mmd' % mode, 'w').write('\n'.join(mm) + '\n')
    with open('rom/rom_data/flow/mode_%s.csv' % mode, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(['kind', 'a', 'a_addr', 'b', 'b_addr', 'source'])
        for n in nodes: w.writerow(['node', n, '0x' + F[n][0], '', '', 'code: rom/code/tf_decompiled.c header "// ==== %s %s"%s' % (F[n][0], n, '; root: contains an address cited by rules/modes/%s.md' % mode if n in roots else '')])
        for a, b in edges: w.writerow(['edge', a, '0x' + F[a][0], b, '0x' + F[b][0], 'code: call to %s in the body of %s (0x%s)' % (b, a, F[a][0])])
    open('docs/flow/mode_%s.md' % mode, 'w').write('# Mode diagram: %s\n\nFrom the decompile by `rom/tools/gen_flow_modes.py` (tag code): %d nodes (%d roots = functions containing the addresses cited by `rom/rules/modes/%s.md`), %d edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.\n\n```mermaid\n%s\n```\n' % (mode, len(nodes), len(roots), mode, len(edges), '\n'.join(mm)))
    idx.append((mode, len(roots), len(nodes), len(edges)))
    print(mode, len(roots), len(nodes), len(edges))
p = 'docs/functional_diagram.md'; s = open(p).read()
s = re.sub(r'\n## Per mode.*', '', s, flags=re.S)
s += '\n## Per mode\n\nOne diagram per mode spec (`rom/tools/gen_flow_modes.py`, code): ' + '; '.join('[%s](flow/mode_%s.md) (%d roots, %d nodes, %d edges)' % (m, m, r, n, e) for m, r, n, e in idx) + '.\n'
open(p, 'w').write(s)
