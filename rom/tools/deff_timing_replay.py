#!/usr/bin/env python3
"""timing.json + frames/NNNN.png per display effect from the replay (rom_data/dmd_replay/deff_NNN/{frames.npz,frames.csv,draws.csv,events.csv}), the ROM's own code run in
Unicorn (tools/replay/deff_replay.py): replaces the capture-derived deff folders (STRICT RULE 4). Same schema as before (frames, pages with images and texts, sounds, leffs,
ended_ms), the source declared "replay". 1 replay tick = 16 ms (inferred standard SAM tick, rom_data/dmd_tick.csv).
text: str / font (a2) / flags (a3) / color (stack arg) / x / y / page from text_draw_str 0x21878; helper, call_site, msg_id and source (the ROM's format) from the text helper
logged just before it (draws.csv kind `helper`; msg_id -> tables.msg). image: bitmap_draw 0x23d28 / bitmap_draw2 0x23c7c.
Usage: TF_ROM=tf_180.bin deff_timing_replay.py REPLAY_DIR OUT_DIR   (OUT_DIR/deff_NNN/timing.json, frames/)"""
import sys, os, csv, json, struct, shutil
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tables
from rom import u32, u16, u8
TICK_MS = 16
HELPER_NAME = {'text_printf_msg': 'text_printf_msg_page'}

def s32(v):
    v = int(v); return v - (1 << 32) if v >= 1 << 31 else v

def convert(src, dst, did, summ):
    rows = lambda n: list(csv.DictReader(open(os.path.join(src, n), newline=''))) if os.path.exists(os.path.join(src, n)) else []
    runs, draws, ev = rows('frames.csv'), rows('draws.csv'), rows('events.csv')
    uniq = np.load(os.path.join(src, 'frames.npz'))['frames'] if os.path.exists(os.path.join(src, 'frames.npz')) else []
    os.makedirs(os.path.join(dst, 'frames'), exist_ok=True)
    for i, a in enumerate(uniq): Image.fromarray((np.clip(a, 0, 15) * 17).astype(np.uint8)).save(os.path.join(dst, 'frames', '%04d.png' % i))
    frames = []
    for r in runs:
        t, d, f = int(r['tick']) * TICK_MS, max(1, int(r['duration_ticks'])) * TICK_MS, int(r['frame'])
        if frames and frames[-1]['i'] == f: frames[-1]['dur_ms'] += d
        else: frames.append(dict(i=f, t_ms=t, dur_ms=d))
    pages = [dict(t_ms=int(r['tick']) * TICK_MS, fg=int(r['fg_page']), bg=int(r['bg_page']), images=[], texts=[]) for r in runs]
    helper = None
    for d in draws:
        k = int(d['flips_before']); t = int(d['tick']) * TICK_MS
        if d['kind'] == 'helper': helper = (d['arg'].split('|', 1), d['caller']); continue
        if k >= len(pages): continue      # drawn after the last flip
        pg = pages[k]
        if d['kind'] == 'image':
            pg['images'].append(dict(t_ms=t, img=int(d['arg']), page=int(d['page']), x=s32(d['x']), y=s32(d['y']), fn=None, lr=d['caller'][2:]))
        elif d['kind'] == 'text':
            tx = dict(t_ms=t, str=d['arg'], font=int(d['p5']), flags=int(d['p6']), x=s32(d['x']), y=s32(d['y']), color=int(d['p7'] or 0), width=-1, page=int(d['page']))
            if helper:
                (name, arg), lr = helper; helper = None
                tx['call_site'] = lr[2:]; tx['helper'] = HELPER_NAME.get(name, name)
                if 'msg' in name: tx['msg_id'] = int(arg); tx['source'] = tables.msg(int(arg))
                else: tx['source'] = arg
            pg['texts'].append(tx)
    snd = [dict(t_ms=int(e['tick']) * TICK_MS, call='0x%03x' % int(e['arg'], 16), via='SNDPLAY', deff=did, lr=e['caller'][2:]) for e in ev if e['kind'] == 'sound']
    lef = [dict(t_ms=int(e['tick']) * TICK_MS, leff=int(e['arg']), lr=e['caller'][2:]) for e in ev if e['kind'] == 'leff']
    a = tables.rec('deffs', did); S = summ.get(did, {})
    ticks = int(S.get('ticks', 0)) * TICK_MS
    meta = dict(deff=did, fn='0x%x' % u32(a), flags=u16(a + 4), priority=u8(a + 6), background=bool(u16(a + 4) & 1),
                source='replay: the ROM code run in Unicorn (tools/replay/deff_replay.py), end %s' % S.get('end', ''),
                ended_ms=ticks if S.get('end') == 'returned' else None, window_ms=ticks,
                note='frames are the two display pages mixed as the hardware does (rule inferred); ticks are the code\'s sleeps, 16 ms each (inferred)',
                frames=frames, pages=pages, sounds=snd, leffs=lef, events=[])
    json.dump(meta, open(os.path.join(dst, 'timing.json'), 'w'), indent=1)

def main(rep, out):
    import re
    summ = {int(m.group(1)): r for r in csv.DictReader(open(os.path.join(rep, 'summary.csv'))) for m in [re.fullmatch(r'(?:deff_)?(\d+)', r['deff'])] if m}
    n = 0
    for i in sorted(summ):
        s = os.path.join(rep, 'deff_%03d' % i)
        if os.path.isdir(s): convert(s, os.path.join(out, 'deff_%03d' % i), i, summ); n += 1
    # runs with test inputs for the callers' state (rom_data/dmd_replay_state/, replay README): they replace the factory-state run of the same effect
    st = os.path.join(os.path.dirname(rep.rstrip('/')), 'dmd_replay_state')
    if os.path.exists(os.path.join(st, 'summary.csv')):
        for r in csv.DictReader(open(os.path.join(st, 'summary.csv'))):
            m = re.match(r'deff_(\d+)_', r['deff'])
            if m and os.path.isdir(os.path.join(st, r['deff'])):
                i = int(m.group(1)); shutil.rmtree(os.path.join(out, 'deff_%03d' % i), ignore_errors=True)
                convert(os.path.join(st, r['deff']), os.path.join(out, 'deff_%03d' % i), i, {i: r}); print('effect', i, 'from', r['deff'])
    print(n, 'effects')
if __name__ == '__main__': main(*sys.argv[1:3])
