#!/usr/bin/env python3
"""Replaces the capture-derived lamp shows by the replay's (STRICT RULE 4, owner 2026-12-01): archives config/shows/lampfx_*.yaml to rom/captures/shows_capture/
(confirm-only, never read by the game), writes the replay shows (lamp_shows_replay.py output dir given) into config/shows/ and rewrites the show / steps /
lamps_used / coils_pulsed / run_ms / loops / capture / note / tag columns of rom_data/io/lamp_effects.csv from them. Usage: lamp_effects_to_replay.py ROOT REPLAY_SHOWS_DIR"""
import sys, os, re, csv, shutil, glob
root, rep = sys.argv[1:3]
sh = os.path.join(root, 'rom/mpf_package/config/shows'); arc = os.path.join(root, 'rom/captures/shows_capture'); os.makedirs(arc, exist_ok=True)
for f in glob.glob(os.path.join(sh, 'lampfx_*.yaml')): shutil.move(f, os.path.join(arc, os.path.basename(f)))
for f in glob.glob(os.path.join(rep, 'lampfx_*.yaml')): shutil.copy(f, sh)
path = os.path.join(root, 'rom/rom_data/io/lamp_effects.csv'); rows = list(csv.DictReader(open(path, encoding='utf-8'))); cols = list(rows[0].keys())
for r in rows:
    f = os.path.join(sh, 'lampfx_%03d.yaml' % int(r['leff']))
    if not os.path.exists(f):
        r.update(show='', steps='', lamps_used='', coils_pulsed='', run_ms='', loops='', capture='replay', note='replay: no lamp change and no coil pulse (the effect draws from game state or caller arguments not replayed)', tag='replay'); continue
    t = open(f, encoding='utf-8').read(); head = t.split('\n')[1]
    d = [int(x) for x in re.findall(r'- duration: (\d+)ms', t)]
    lights = set(re.findall(r'\n    (l_\w+): "', t)); coils = sorted(set(re.findall(r'\n    (c_\w+):\n      action', t)))
    loop = 'loops in the ROM' in head or 'until stopped' in head
    r.update(show='lampfx_%03d' % int(r['leff']), steps=str(len(d)), lamps_used=str(len(lights)), coils_pulsed=' '.join(coils), run_ms=str(sum(d)), loops='yes' if loop else '', capture='cap' if loop else 'natural',
             note=head.split('(replay, tools/replay/leff_replay.py). ')[-1].rstrip('.'), tag='replay')
w = csv.DictWriter(open(path, 'w', newline='', encoding='utf-8'), fieldnames=cols); w.writeheader(); w.writerows(rows)
