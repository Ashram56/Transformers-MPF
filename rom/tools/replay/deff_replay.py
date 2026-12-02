#!/usr/bin/env python3
"""Replay of the display effects of Transformers Pro 1.80 (tf_180): the ROM's own code run in Unicorn (ARM7), source label `replay`
(knowledge/rom_replay.md in Stern-SAM-Decryption). Port of Iron-Man-Vault tools/deff_render.py; NOT a PinMAME capture.

What runs (executed, nothing skipped): the effect function of the deff table (file 0xce7c4 + id*8: u32 fn, u16 flags, u8 priority; code, decompile
deff_start_core 0x00020498), the drawing routines bitmap_draw 0x23d28 / bitmap_blit, text_draw_str 0x21878 (fonts), dmd_flip 0x201bc, dmd_page_alloc.
What is replaced (stubs, the state is ours): task_sleep 0x0000acfc (returns at once, its argument is logged, OS tick = running sum, max(n,1));
the flash bank register 0x02580000 (FUN_00011274 writes it, reads 0x01180000 & 15) is modelled; the sound start 0x24ae4 returns.
Frame = one call of dmd_show_pages 0x00020134 (fg page R0, bg page R1; it writes the registers 0x01100020 / 0x01100022): the two pages
(0x01080000 + page x 0x1000, 128 x 32 bytes, low nibble = level, high nibble = mask) are read and mixed dot = (bg & m) | (fg & ~m), m = fg >> 4
(mixer rule: hardware, not in the ROM, tag inferred, same as the other SAM games).
Initial state: RAM = ROM image up to 0x34058 (boot), zero above; task block of the effect at task_current (0x314b0) with +0x24 = effect id.
Limits: one path per run (state = factory zeros, no NVRAM, no game state); tasks do not interleave; ticks are the code's sleeps, not measured.
Usage: deff_replay.py ROM OUTDIR [ids...]   -> OUTDIR/deff_NNN/{frames.npz, frames.csv, draws.csv}, OUTDIR/summary.csv"""
import sys, os, struct, csv, hashlib, collections
import numpy as np
from unicorn import *
from unicorn.arm_const import *

TASK_SLEEP = 0xacfc; SHOW_PAGES = 0x20134; BITMAP_DRAW = 0x23d28; TEXT_DRAW_STR = 0x21878; SOUND = (0x24ae4,)
TASKPTR = 0x314b0; SEED = 0x314b4; FAKE_TASK = 0x00800400; PAGE_BASE = 0x01080000; DEFF_TABLE = 0xce7c4
TICK_CAP = int(os.environ.get('RENDER_TICKS', 3000)); FRAME_CAP = 1500; CAP = int(os.environ.get('DEFF_CAP', 40_000_000))
ROM = None

def make():
    mu = Uc(UC_ARCH_ARM, UC_MODE_ARM)
    mu.mem_map(0x0, 0x100000); mu.mem_write(0x0, ROM[:0x34058])
    mu.mem_map(0x01000000, 0x80000); mu.mem_write(0x01000000, ROM[0x40000:0x40000 + 0x6f090])
    mu.mem_map(0x04000000, 0x800000); mu.mem_write(0x04000000, ROM[:0x800000])
    mu.mem_map(0x04800000, 0x800000); mu.mem_write(0x04800000, ROM[:0x800000])
    for a, n in ((0x02000000, 0x200000), (0x02580000, 0x1000), (0x01180000, 0x1000), (0x01100000, 0x10000), (0x01080000, 0x80000), (0x02400000, 0x1000),
                 (0xfffe0000, 0x20000), (0xffe00000, 0x1000), (0x00800000, 0x10000)):
        mu.mem_map(a, n)
    return mu

def mix(fg, bg):
    m = fg >> 4
    return (((bg & m) | (fg & ~m)) & 0x0f).astype(np.uint8)

def tournament_record():
    """A valid tournament record 0 of NVRAM (tournament_get 0x1ec30 reads 0x02100000 + DAT_02100bb8 * 300; valid = u16 at +0x128 equals ~FUN_00001c50(record, 0x128), the
    checksum 0x1c50; type u32 at +0x124 = 4 is what the attract pages 0x276a8.. test). Test inputs chosen by us, not ROM data: +0x28 = 1, +0x2c = 1, +0x31 = 2, +0x34 = "TEST", +0x4c = 5.
    Set with env DEFF_TOURN=1 (the pages of effect 1 that return at once without a tournament)."""
    r = bytearray(0x12a)
    struct.pack_into('<I', r, 0x124, 4); struct.pack_into('<I', r, 0x28, 1); struct.pack_into('<I', r, 0x2c, 1); r[0x31] = 2; r[0x34:0x38] = b'TEST'; struct.pack_into('<I', r, 0x4c, 5); struct.pack_into('<I', r, 0x10c, 367372800 + 5 * 86400)   # page 0x277e8: end = +0xfc (start 0) + +0x10c; the clock without RTC reads 2011-08-03 23:00 = 367372800 s (FUN_0000c624 default, FUN_0000c29c); end = now + 5 days
    c = 0
    for b in r[:0x128]: c = (((b + (c & 0xffff)) * 0x10000) & 0xffffffff)
    c = 0
    for b in r[:0x128]: c = ((b + (c & 0xffff)) & 0xffff)
    struct.pack_into('<H', r, 0x128, (~c) & 0xffff)
    return bytes(r)

def nvram_inputs():
    """Test inputs written to NVRAM (ours, not ROM data; the checks that read them are code): tournament record 0 (type 4), record 1 (type 2, read by FUN_0001ec8c 0x1ec8c
    for the pages 0x27a70.., valid checksum 0x1c50) and the custom message block at 0x02110040 (FUN_00004d08 0x4d08: 0x40 text bytes, +0x40 = 0, +0x41 flag != 0, +0x42 = ~(8-bit sum of
    the first 0x42 bytes), FUN_00001bdc)."""
    out = [(0x02100000, tournament_record())]
    r = bytearray(0x12a); struct.pack_into('<I', r, 0x124, 2); r[0x31] = 3; r[0x34:0x38] = b'TEST'
    c = 0
    for b in r[:0x128]: c = (b + c) & 0xffff
    struct.pack_into('<H', r, 0x128, (~c) & 0xffff); out.append((0x02100000 + 300, bytes(r)))
    m = bytearray(0x43); m[0:11] = b'HELLO\nWORLD'; m[0x41] = 1; m[0x42] = (~sum(m[:0x42])) & 0xff
    out.append((0x02110040, bytes(m)))
    out.append((0x02110984, struct.pack('<4I', 1000000, 2000000, 3000000, 4000000)))   # last score of player 1 for pages 1-4 (FUN_0001c174 0x1c174: (&DAT_02110984)[(page-1) + (current_player-1) x 5])
    return out

SNAP = None
def boot_snapshot():
    """Factory state (code): FUN_00023758 0x00023758 (image heap header at 0x01098000, as Iron Man's image_heap_init 0x2725c) then factory_reset_state FUN_000265e8 0x000265e8
    (the same function as Iron Man's 0x2a06c: adjustments, audits, hstd tables 1-9 reset to their default entries, replay blocks). The names come from the exact body match
    with Iron Man (rom_data/function_names_ironman_match.csv: inferred names, the bodies are the code). RAM above 0x34058, NVRAM 0x02000000 and the heap are then reused by every run.
    Off with env DEFF_NOBOOT=1 (all-zero state, as in the first run)."""
    global SNAP
    if SNAP is None:
        mu = make(); mu.mem_map(0x00810000, 0x10000)
        def unm(uc, a, ad, sz, v, ud):
            try: uc.mem_map(ad & ~0xfff, 0x1000)
            except UcError: return False
            return True
        mu.hook_add(UC_HOOK_MEM_UNMAPPED, unm)
        mu.hook_add(UC_HOOK_CODE, lambda uc, a, sz, ud: uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR)), begin=TASK_SLEEP, end=TASK_SLEEP)
        for fn in (0x23758, 0x265e8):
            mu.reg_write(UC_ARM_REG_SP, 0x0080e000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
            try: mu.emu_start(fn, 0x00800000, count=50_000_000)
            except UcError as e: print('boot snapshot: error in %#x: %s pc=%#x' % (fn, e, mu.reg_read(UC_ARM_REG_PC)), file=sys.stderr)
        SNAP = (bytes(mu.mem_read(0x34058, 0x100000 - 0x34058)), bytes(mu.mem_read(0x02000000, 0x130000)), bytes(mu.mem_read(0x01098000, 0x8000)))
    return SNAP

def run(deff_id, fn, words=None, seed=None):
    mu = make(); R = lambda n: mu.reg_read(UC_ARM_REG_R0 + n)
    st = {'tick': 0, 'stop': None, 'draws': [], 'flips': [], 'sleeps': 0}
    if not os.environ.get('DEFF_NOBOOT'):
        sn = boot_snapshot(); mu.mem_write(0x34058, sn[0]); mu.mem_write(0x02000000, sn[1]); mu.mem_write(0x01098000, sn[2])
    if os.environ.get('DEFF_TOURN'):
        for a, b in nvram_inputs(): mu.mem_write(a, b)
    for spec in filter(None, os.environ.get('DEFF_RAM', '').split(',')):      # test inputs (ours): ADDR:SIZE:VALUE written after the factory state, e.g. the queue words a caller fills (0x353cc:2:1)
        a, n, v = (int(x, 0) for x in spec.split(':')); mu.mem_write(a, v.to_bytes(n, 'little'))
    mu.mem_write(FAKE_TASK, bytes(0x70)); mu.mem_write(FAKE_TASK + 0x24, struct.pack('<H', deff_id)); mu.mem_write(TASKPTR, struct.pack('<I', FAKE_TASK))
    for off, v in (words or {}).items(): mu.mem_write(FAKE_TASK + off, struct.pack('<I', v & 0xffffffff))
    if seed is not None: mu.mem_write(SEED, struct.pack('<I', seed & 0xffffffff))     # LCG state of FUN_0000ba64 (x = x * 0x19660d + 1), read by random_below 0xba94
    mu.reg_write(UC_ARM_REG_SP, 0x0080f000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
    def unm(uc, access, addr, size, value, ud):
        try: uc.mem_map(addr & ~0xfff, 0x1000)
        except UcError: return False
        return True
    mu.hook_add(UC_HOOK_MEM_UNMAPPED, unm)
    bank = {'cur': 0}
    def bankw(uc, access, addr, size, value, ud):      # FUN_00011274: *0x02580000 = bank; returns *0x01180000 & 15 (the current bank, to restore it)
        uc.mem_write(0x01180000, struct.pack('<H', value & 0xf))
        if value != bank['cur'] and value * 0x800000 < len(ROM):
            bank['cur'] = value; blk = ROM[value * 0x800000:(value + 1) * 0x800000]
            uc.mem_write(0x04800000, blk + bytes(0x800000 - len(blk)))
    mu.hook_add(UC_HOOK_MEM_WRITE, bankw, begin=0x02580000, end=0x02580003)
    def hook_sleep(uc, addr, size, ud):
        n = R(0); st['sleeps'] += 1; st['tick'] += max(n, 1)
        site = uc.reg_read(UC_ARM_REG_LR) - 4
        if 0x20220 <= site < 0x20244: site = st.get('fs_lr', 0) - 4        # deff_frame_sleep 0x20220: the wait site is its caller
        st.setdefault('sleep_list', []).append((site, n))
        if st['tick'] > TICK_CAP: st['stop'] = 'tick_cap'; uc.emu_stop(); return
        uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR))
    def hook_show(uc, addr, size, ud):
        fgp, bgp = R(0), R(1)
        if fgp < 0x1e and bgp < 0x1e:
            st['flips'].append((st['tick'], fgp, bgp, uc.reg_read(UC_ARM_REG_LR) - 4, bytes(uc.mem_read(PAGE_BASE + fgp * 0x1000, 0x1000)), bytes(uc.mem_read(PAGE_BASE + bgp * 0x1000, 0x1000))))
            if len(st['flips']) > FRAME_CAP: st['stop'] = 'frame_cap'; uc.emu_stop()
    def hook_draw(uc, addr, size, ud):
        sp = uc.reg_read(UC_ARM_REG_SP); a = [R(0), R(1), R(2), R(3)] + list(struct.unpack('<3i', bytes(uc.mem_read(sp, 12))))
        lr = uc.reg_read(UC_ARM_REG_LR) - 4
        if addr == TEXT_DRAW_STR:
            s = bytearray(); p = a[0]
            try:
                while len(s) < 200:
                    b = bytes(uc.mem_read(p, 1))[0]
                    if b == 0: break
                    s.append(b); p += 1
            except UcError: pass
            st['draws'].append((st['tick'], 'text', bytes(s).decode('latin1'), (a[1] - PAGE_BASE) // 0x1000, a[4], a[5], a[2], a[3], a[6], lr, len(st['flips'])))
        else:
            st['draws'].append((st['tick'], 'image', a[0], a[1], a[2], a[3], a[4], '', '', lr, len(st['flips'])))
    HELPERS = {0x21660: 'text_printf_msg', 0x215ac: 'text_draw_msg_page', 0x217b4: 'text_printf_msg_fit_page', 0x2174c: 'text_draw_msg_fit',
               0x21838: 'text_draw_str_page', 0x21a78: 'text_printf_page', 0x21b4c: 'text_draw_str_fit_page'}
    def hook_helper(uc, addr, size, ud):     # the text helpers (entry only, still executed): message id (r0, *_msg*) or format / string pointer (r0), page index (r1)
        if 'msg' in HELPERS[addr]: arg = '%s|%d' % (HELPERS[addr], R(0) & 0xffff)
        else:
            s = bytearray(); p = R(0)
            try:
                while len(s) < 200:
                    b = bytes(uc.mem_read(p, 1))[0]
                    if b == 0: break
                    s.append(b); p += 1
            except UcError: pass
            arg = '%s|%s' % (HELPERS[addr], bytes(s).decode('latin1'))
        st['draws'].append((st['tick'], 'helper', arg, R(1), '', '', '', '', '', uc.reg_read(UC_ARM_REG_LR) - 4, len(st['flips'])))
    for a in HELPERS: mu.hook_add(UC_HOOK_CODE, hook_helper, begin=a, end=a)
    mu.hook_add(UC_HOOK_CODE, lambda uc, a, sz, ud: st.__setitem__('fs_lr', uc.reg_read(UC_ARM_REG_LR)), begin=0x20220, end=0x20220)
    mu.hook_add(UC_HOOK_CODE, lambda uc, a, sz, ud: st.__setitem__('random_calls', st.get('random_calls', 0) + 1), begin=0xba94, end=0xba94)      # random_below (entry only counted, still executed)
    mu.hook_add(UC_HOOK_CODE, hook_sleep, begin=TASK_SLEEP, end=TASK_SLEEP)
    mu.hook_add(UC_HOOK_CODE, hook_show, begin=SHOW_PAGES, end=SHOW_PAGES)
    for a in (TEXT_DRAW_STR, BITMAP_DRAW, 0x23c7c): mu.hook_add(UC_HOOK_CODE, hook_draw, begin=a, end=a)
    def hook_sound(uc, ad, sz, ud):     # sound start 0x24ae4(call): logged, not run (rom_data/sound/sound_call_uses.csv)
        st.setdefault('sounds', []).append((st['tick'], R(0), uc.reg_read(UC_ARM_REG_LR) - 4)); uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR))
    for a in SOUND: mu.hook_add(UC_HOOK_CODE, hook_sound, begin=a, end=a)
    mu.hook_add(UC_HOOK_CODE, lambda uc, ad, sz, ud: st.setdefault('leffs', []).append((st['tick'], R(0), uc.reg_read(UC_ARM_REG_LR) - 4)), begin=0x7c10, end=0x7c10)   # leff_start(id): logged, still executed
    mu.hook_add(UC_HOOK_CODE, lambda uc, ad, sz, ud: (st.__setitem__('stop', 'returned'), uc.emu_stop()), begin=0x800000, end=0x800003)
    # task_create FUN_0000ac20(fn, 0, stack size) -> task block: the child is queued (block at 0x00810000 + k x 0x100, zeroed) and run after its parent
    # returns, one at a time (limit 4 of the README: no interleaving); the block keeps the words the parent stored after the call (+0x30 = round...)
    queue = []
    def hook_create(uc, addr, size, ud):
        blk = 0x00810000 + 0x100 * len(queue)
        if len(queue) < 64:
            uc.mem_write(blk, bytes(0x100)); uc.mem_write(blk + 0x24, struct.pack('<H', deff_id)); queue.append((R(0), blk))
            uc.reg_write(UC_ARM_REG_R0, blk)
        else: uc.reg_write(UC_ARM_REG_R0, 0)
        uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR))
    mu.mem_map(0x00810000, 0x10000)
    mu.hook_add(UC_HOOK_CODE, hook_create, begin=0xac20, end=0xac20)
    st['children'] = 0
    entry, blkp = fn, FAKE_TASK
    while True:
        st['stop'] = None
        mu.mem_write(TASKPTR, struct.pack('<I', blkp)); mu.reg_write(UC_ARM_REG_SP, 0x0080f000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
        try: mu.emu_start(entry, 0x00800000, count=CAP)
        except UcError as e: st['stop'] = st['stop'] or 'error:%s pc=%x' % (e, mu.reg_read(UC_ARM_REG_PC))
        if st['stop'] is None: st['stop'] = 'returned' if mu.reg_read(UC_ARM_REG_PC) == 0x00800000 else 'cap'
        if st['stop'] in ('tick_cap', 'frame_cap') or st['children'] >= len(queue): break
        entry, blkp = queue[st['children']]; st['children'] += 1
        st['draws'].append((st['tick'], 'task', hex(entry), '', '', '', '', '', '', 0, len(st['flips'])))
    return st

def pack(flips):
    uniq = {}; frames = []; runs = []
    for tick, fgp, bgp, site, fgb, bgb in flips:
        fg = np.frombuffer(fgb, np.uint8).reshape(32, 128); bg = np.frombuffer(bgb, np.uint8).reshape(32, 128)
        fr = mix(fg, bg); h = hashlib.sha1(fr.tobytes()).hexdigest()
        if h not in uniq: uniq[h] = len(frames); frames.append(fr)
        runs.append({'tick': tick, 'dur': 0, 'frame': uniq[h], 'site': hex(site), 'fg': fgp, 'bg': bgp, 'mask': int((fg >> 4).any())})
    for a, b in zip(runs, runs[1:]): a['dur'] = b['tick'] - a['tick']
    return frames, runs

def period(seq, maxp=400):
    n = len(seq)
    for p in range(1, min(maxp, n // 3) + 1):
        if seq[n - p:] == seq[n - 2 * p:n - p] == seq[n - 3 * p:n - 2 * p]: return p
    return None

def durations(out):
    """rom_data/dmd_durations.csv (method D of Stern-SAM-Decryption knowledge/dmd_animation_durations.md): every task_sleep logged with its call site, three states
    (default, random seed A, random seed B; the task words +0x30.. stay zero: caller states are not enumerated, said in notes)."""
    rows = []
    for i in range(1, 0x9b):
        fn, fl, pr = struct.unpack_from('<IHB', ROM, DEFF_TABLE + 8 * i)
        if fn == 0:
            rows.append(dict(animation_id=i, entry_addr='0x0', cls='empty', ticks=0, notes='deff table record has no function')); continue
        res = []
        st = run(i, fn, None, None); res.append(('default', st['stop'], st.get('sleep_list', []), st))
        if st.get('random_calls'):      # random_below 0xba94 reached: the path may depend on the draw, so two more seeds are run
            for name, seed in (('seed_a', 12345), ('seed_b', 0xdeadbeef)):
                st = run(i, fn, None, seed); res.append((name, st['stop'], st.get('sleep_list', []), st))
        outs = []
        for name, why, sl, st in res:
            if why == 'returned': cls = 'finite'; t = sum(max(n, 0) for _, n in sl); loop = ''
            else:
                per = period(sl)
                if per: cls = 'loop'; t = sum(n for _, n in sl[-per:]); loop = hex(sl[-per][0])
                else: cls = 'unmeasured'; t = ''; loop = ''
            outs.append((cls, t, loop, sl, why))
        cl = {o[0] for o in outs}; tt = [o[1] for o in outs if o[1] != '']
        stable = 'yes' if len({(o[0], o[1]) for o in outs}) == 1 else 'no'
        cls = outs[0][0] if len(cl) == 1 else 'state_dependent'
        sl = outs[0][3]; cnt = collections.Counter(sl)
        r = dict(animation_id=i, entry_addr=hex(fn), cls=cls, ticks=outs[0][1] if cls != 'state_dependent' else '', min_ticks=min(tt) if tt else '', max_ticks=max(tt) if tt else '',
                 end_addr=hex(sl[-1][0]) if cls == 'finite' and sl else '', loop_addr=outs[0][2], states_tested=len(res), state_stable=('single' if len(res) == 1 else stable),
                 wait_sites=' '.join('%x:%dx%d' % (a, t, n) for (a, t), n in cnt.items()),
                 notes='first run stops: %s; task words zero (caller states not enumerated)' % outs[0][4])
        if cls == 'finite' and not sl: r['cls'] = 'empty'; r['ticks'] = 0
        r['notes'] += '; random_below reached: %s' % ('yes, 3 states' if len(res) > 1 else 'no')
        rows.append(r); print(r['animation_id'], r['cls'], r.get('ticks'), len(res), flush=True)
    cols = ['game', 'animation_id', 'kind', 'board', 'entry_addr', 'class', 'ticks', 'ms', 'min_ticks', 'max_ticks', 'end_addr', 'loop_addr', 'decider_addr', 'method', 'notes', 'states_tested', 'state_stable', 'wait_sites']
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(cols)
        for r in rows:
            ticks = r.get('ticks', ''); ms = '%.3f' % (ticks * 16.0) if isinstance(ticks, int) and r['cls'] in ('finite', 'loop', 'empty') else ''
            w.writerow(['transformers_pro', r['animation_id'], 'deff', 'main_cpu', r['entry_addr'], r['cls'], ticks, ms, r.get('min_ticks', ticks), r.get('max_ticks', ticks), r.get('end_addr', ''), r.get('loop_addr', ''), '', 'exec_hooked', r['notes'], r.get('states_tested', ''), r.get('state_stable', ''), r.get('wait_sites', '')])

def main():
    global ROM
    rom, out = sys.argv[1:3]; ROM = open(rom, 'rb').read()
    assert hashlib.sha1(ROM).hexdigest() == '62e1328e8462680694157aca266055d57347e904', 'not tf_180'
    args = sys.argv[3:]
    if args and args[0] == 'durations': return durations(out)
    os.makedirs(out, exist_ok=True); summ = []
    jobs = []
    if args and args[0] == 'attract':
        # effect 1 (deff_001_game_over 0x0103c584) is a driver: table at 0x30d10 of 39 (condition fn, page task fn) pairs; each page task is run alone, rounds 1 and 2
        # (+0x30 = round, as the driver stores it after task_create); the condition is not evaluated (state), so a page the ROM would skip in the factory state is shown too.
        for k in range(39):
            c, t = struct.unpack_from('<II', ROM, 0x30d10 + 8 * k)
            for r in (1, 2): jobs.append((1, t, {0x30: r}, 'deff_001/page_%02d_r%d' % (k, r), 'cond=%#x' % c))
    elif args and args[0] == 'words':
        # words ID off=val,off=val ... one job per spec: the caller's task words (task+0x30, +0x34 ...) of effects that return when they are 0 (50, 51, 124, 125)
        for spec in args[1:]:
            i, _, kv = spec.partition(':'); w = {int(a, 0): int(b, 0) for a, b in (x.split('=') for x in kv.split(','))}
            fn, fl, pr = struct.unpack_from('<IHB', ROM, DEFF_TABLE + 8 * int(i))
            jobs.append((int(i), fn, w, 'deff_%03d_%s' % (int(i), kv.replace('=', '').replace(',', '_')), 'words ' + kv))
    else:
        for i in ([int(x) for x in args] or list(range(1, 0x9b))):
            fn, fl, pr = struct.unpack_from('<IHB', ROM, DEFF_TABLE + 8 * i)
            if fn: jobs.append((i, fn, None, 'deff_%03d' % i, ''))
    for i, fn, words, sub, note in jobs:
        st = run(i, fn, words); frames, runs = pack(st['flips'])
        d = '%s/%s' % (out, sub); os.makedirs(d, exist_ok=True)
        if frames: np.savez_compressed(d + '/frames.npz', frames=np.array(frames))
        with open(d + '/frames.csv', 'w', newline='') as fh:
            w = csv.writer(fh); w.writerow(['seq', 'tick', 'duration_ticks', 'frame', 'flip_site', 'fg_page', 'bg_page', 'mask_used'])
            for k, r in enumerate(runs): w.writerow([k, r['tick'], r['dur'], r['frame'], r['site'], r['fg'], r['bg'], r['mask']])
        with open(d + '/draws.csv', 'w', newline='') as fh:
            w = csv.writer(fh); w.writerow(['seq', 'tick', 'kind', 'arg', 'page', 'x', 'y', 'p5', 'p6', 'p7', 'caller', 'flips_before'])
            for k, r in enumerate(st['draws'][:int(os.environ.get('DEFF_DRAWCAP', 3000))]):
                w.writerow([k] + list(r[:9]) + [hex(r[9]), r[10]])
        with open(d + '/events.csv', 'w', newline='') as fh:
            w = csv.writer(fh); w.writerow(['tick', 'kind', 'arg', 'caller'])
            for t, a, lr in st.get('sounds', []): w.writerow([t, 'sound', hex(a), hex(lr)])
            for t, a, lr in st.get('leffs', []): w.writerow([t, 'leff', a, hex(lr)])
        summ.append((sub, hex(fn), st['stop'], len(st['flips']), len(frames), st['tick'], len(st['draws']), st['children']))
        print(summ[-1], flush=True)
    with open(out + '/summary.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['deff', 'fn', 'end', 'flips', 'unique_frames', 'ticks', 'draws', 'child_tasks']); w.writerows(summ)

if __name__ == '__main__': main()
