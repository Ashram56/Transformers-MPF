"""MPF shows for the ROM's lamp effects from the leff `replay` (rom_data/leff_replay.csv, tools/replay/leff_replay.py), not from a PinMAME capture.
Plane to colour (code, lamp_compositor_tick 0x73cc: two output planes): lamp in both planes ffffff, in one plane 7f7f7f, none 000000.
Time: 1 replay tick = 16 ms (inferred standard SAM tick, rom_data/dmd_tick.csv). Lamp number n = matrix index of rom_data/io/lamp_matrix_map.csv.
Usage: TF_ROM=tf_180.bin lamp_shows_replay.py DATA_DIR PKG_DIR OUT_SHOWS_DIR"""
import sys, os, csv
import lamp_shows as L

def main(data, pkg, out):
    lights, coilnames = L.names(pkg)
    mm = {int(r['lamp_number']): (int(r['byte']), int(r['bit_mask'], 16)) for r in csv.DictReader(open(os.path.join(data, 'io/lamp_matrix_map.csv')))}
    summ = {int(r['leff']): r for r in csv.DictReader(open(os.path.join(data, 'leff_replay_summary.csv')))}
    snaps = {}
    for r in csv.DictReader(open(os.path.join(data, 'leff_replay.csv'))):
        snaps.setdefault(int(r['leff']), []).append((int(r['tick']), r['lamp_bits_b0p0_b1p0_b0p1_b1p1'].split()))
    cp = {}   # coil pulses logged at coil_pulse 0x5e20 / coil_pulse_fn 0x5e70 (r0 = coil, r1 = ms), rom_data/leff_replay_coils.csv
    for r in csv.DictReader(open(os.path.join(data, 'leff_replay_coils.csv'))):
        if int(r['r0_coil']) in coilnames: cp.setdefault(int(r['leff']), {}).setdefault(int(r['tick']) * 16, {})[coilnames[int(r['r0_coil'])]] = '%dms' % int(r['r1'])
    os.makedirs(out, exist_ok=True); n = 0; rows = []
    for i in sorted(set(snaps) | set(cp)):
        sn = snaps.get(i, [])
        evs = []; prev = {}
        for t, p in sn:
            b0 = bytes.fromhex(p[0]); b1 = bytes.fromhex(p[1]); ch = {}
            for num, (by, mk) in mm.items():
                if num not in lights: continue
                on = bool(b0[by] & mk) + bool(b1[by] & mk)
                col = 'ffffff' if on == 2 else ('7f7f7f' if on == 1 else '000000')
                if prev.get(num, '000000') != col or (num not in prev and col != '000000'): ch[lights[num]] = col
                prev[num] = col
            if ch: evs.append((t * 16, {'lights': ch, 'coils': {}}))
        for t, cc in cp.get(i, {}).items():
            for e in evs:
                if e[0] == t: e[1]['coils'].update(cc); break
            else: evs.append((t, {'lights': {}, 'coils': dict(cc)}))
        evs.sort(key=lambda e: e[0])
        if not evs: rows.append((i, 0)); continue
        s = summ[i]; end = max(int(s['ticks']) * 16, evs[-1][0] + 16); body = evs; note = ''
        if s['end'] == 'cap' and len(evs) > 1:
            fp = L.find_period(evs)
            if fp:
                s0, k, per = fp; state = {}
                for _, x in evs[:s0 + 1]: state.update(x['lights'])
                body = [(0, {'lights': dict(state), 'coils': dict(evs[s0][1]['coils'])})] + [(t - evs[s0][0], x) for t, x in evs[s0 + 1:s0 + k]]; end = per
                note = 'loops in the ROM (period %d ms)' % per
            else: note = 'runs until stopped; no exact repeat within the replay cap, show is the replay'
        elif s['end'] == 'cap': note = 'sets this lamp state and holds it until stopped'
        else: note = 'ends by itself after %d ms' % end
        L.dump_show(os.path.join(out, 'lampfx_%03d.yaml' % i),
                    ['ROM lamp effect (leff) %d, from the ROM code run in Unicorn (replay, tools/replay/leff_replay.py). %s.' % (i, note),
                     'Colors: ffffff = on (both planes), 7f7f7f = one plane only (dim), 000000 = off. 16 ms per tick (inferred). Coils: coil_pulse 0x5e20 / coil_pulse_fn 0x5e70 calls of the effect (ms = 2nd argument).'],
                    L.to_steps(body, end)); n += 1; rows.append((i, len(body)))
    print(n, 'shows from the replay;', sum(1 for _, k in rows if not k), 'effects without a lamp of their own')

if __name__ == '__main__': main(*sys.argv[1:4])
