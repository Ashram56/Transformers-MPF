#!/usr/bin/env python3
"""Renders the flow diagrams docs/flow/*.mmd (generated from rom/code/tf_decompiled.c by gen_flow.py / gen_flow_modes.py) as SVG files docs/flow/*.svg,
readable without Mermaid: columns by call depth (roots left), one box per function with its ROM address, one curve per call read in the caller's body.
No dependency. Usage (repository root): python3 rom/tools/render_flow_svg.py"""
import re, glob, os, html
COL = {'root': ('#ffd9a0', '#a60'), 'named': ('#d6e9ff', '#336'), 'gen': ('#eeeeee', '#999')}
W, H, GX, GY, PAD = 330, 30, 150, 8, 40
def render(path):
    nodes = {}; order = []; edges = []
    for l in open(path, encoding='utf-8'):
        m = re.match(r'\s*(n\w+)\["(.*)"\]:::(\w+)', l)
        if m: nodes[m.group(1)] = (m.group(2).split('\\n'), m.group(3)); order.append(m.group(1)); continue
        m = re.match(r'\s*(n\w+) --> (n\w+)', l)
        if m: edges.append((m.group(1), m.group(2)))
    layer = {n: 0 for n in order if nodes[n][1] == 'root'}
    for _ in range(4):
        for a, b in edges:
            if a in layer and b not in layer: layer[b] = layer[a] + 1
    for n in order: layer.setdefault(n, 1)
    cols = {}
    for n in order: cols.setdefault(layer[n], []).append(n)
    pos = {}
    for c, ns in cols.items():
        for i, n in enumerate(ns): pos[n] = (PAD + c * (W + GX), PAD + 30 + i * (H + GY))
    width = PAD * 2 + (max(cols) + 1) * W + max(cols) * GX
    height = PAD * 2 + 30 + max(len(v) for v in cols.values()) * (H + GY)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="monospace" font-size="12">' % (width, height, width, height),
         '<rect width="100%%" height="100%%" fill="#fff"/><text x="%d" y="26" font-size="16" font-weight="bold">%s</text>' % (PAD, html.escape(os.path.basename(path)[:-4])),
         '<text x="%d" y="26" font-size="12" fill="#555">orange = root (cited by the rules spec), blue = named, grey = other; every box carries its ROM address</text>' % (PAD + 330),
         '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#777"/></marker></defs>']
    for a, b in edges:
        if a in pos and b in pos:
            x1, y1 = pos[a][0] + W, pos[a][1] + H / 2; x2, y2 = pos[b][0], pos[b][1] + H / 2
            if x2 <= x1: x1, x2 = pos[a][0], pos[b][0] + W
            dx = (x2 - x1) / 2
            o.append('<path d="M%d,%d C%d,%d %d,%d %d,%d" fill="none" stroke="#777" stroke-opacity="0.35" marker-end="url(#a)"/>' % (x1, y1, x1 + dx, y1, x2 - dx, y2, x2, y2))
    for n in order:
        x, y = pos[n]; lab, cl = nodes[n]; f, s = COL[cl]
        name = html.escape(lab[0][:44] + ('...' if len(lab[0]) > 44 else '')); addr = html.escape(lab[1] if len(lab) > 1 else '')
        o.append('<g><title>%s %s</title><rect x="%d" y="%d" width="%d" height="%d" rx="4" fill="%s" stroke="%s" stroke-width="%d"/><text x="%d" y="%d">%s</text><text x="%d" y="%d" fill="#555">%s</text></g>' % (name, addr, x, y, W, H, f, s, 2 if cl == 'root' else 1, x + 5, y + 12, name, x + 5, y + 25, addr))
    o.append('</svg>')
    open(path[:-4] + '.svg', 'w', encoding='utf-8').write('\n'.join(o))
    return len(nodes), len(edges)
for p in sorted(glob.glob('docs/flow/*.mmd')): print(os.path.basename(p), render(p))
