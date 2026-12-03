#!/usr/bin/env python3
"""Replay of the lamp effects (leffs) of Transformers Pro 1.80 (tf_180): the ROM's own code in Unicorn (ARM7), source label `replay`
(knowledge/rom_replay.md in Stern-SAM-Decryption). NOT a PinMAME capture. Port of the Star Trek / Iron Man method.

Table (code): leff_start 0x00007c10 reads 0x040cfe00 + id x 12: fn u32, flags u16 (+4), lamp group u16 (+6), coil group u16 (+8), priority u8 (+10).
State we give (leff_start's own setup, run as the ROM's code): FUN_00007144 (lamp layer pool init), then, as leff_start does for a lamp group != 0,
FUN_000084cc(group, 0x00036394, 0xff) and FUN_000086d4(group, 0x000363a8); the task block (task_current 0x314b0) has +0x02 = 0x22, +0x28 = id,
+0x2a = priority, +0x2c = flags. The effect runs; task_sleep 0x0000acfc returns at once (ticks logged, tick = running sum, max(n,1)).
Lamp state at each wait = the compositor lamp_compositor_tick 0x000073cc, re-computed in Python from RAM (base 0x36374, blink mask 0x36388, group layer
0x36394 / mask 0x363a8, then the layer chain at 0x31480, next at +0x24, data +0x00, mask +0x14): 2 banks x 10 bytes, blink phase on and off
(80 lamp bits; bit = 0x80 >> (n & 7) of byte n >> 3, n = the matrix index of FUN_00007578; lamp numbers: rom_data/io/lamps.csv).
Limits: one path per run (factory zeros, caller arguments not stored: effects that read task+0x30 pointers see 0); tasks do not interleave; coil pulses
and sounds called by the effect are logged, not run; no hardware timing.
Usage: leff_replay.py ROM OUTCSV [ids]   -> one row per snapshot: leff, seq, tick, lamp bits."""
import sys, struct, csv, hashlib, os
from unicorn import *
from unicorn.arm_const import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deff_replay as D

LEFF_TABLE = 0xcfe00
TASKPTR = D.TASKPTR; FAKE = 0x00800400

def call(mu, fn, args):
    for i, a in enumerate(args): mu.reg_write(UC_ARM_REG_R0 + i, a)
    mu.reg_write(UC_ARM_REG_SP, 0x0080e000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
    mu.emu_start(fn, 0x00800000, count=2_000_000)

def composite(mu):
    rd = lambda a, n: bytes(mu.mem_read(a, n))
    base = rd(0x36374, 20); blink = rd(0x36388, 10); grp = rd(0x36394, 20); gm = rd(0x363a8, 10)
    out = []
    for phase in (0, 1):
        for k in (0, 1):
            row = bytearray(10)
            for j in range(10):
                b = base[j + 10 * k]
                if phase == 0: b &= ~blink[j] & 0xff
                o = (b & ~gm[j] & 0xff) | (grp[j + 10 * k] & gm[j])
                p = struct.unpack('<I', rd(0x31480, 4))[0]; n = 0
                while p and n < 64:
                    m = rd(p + 0x14, 10)[j]; dta = rd(p, 20)[j + 10 * k]
                    o = (o & ~m & 0xff) | (m & dta); p = struct.unpack('<I', rd(p + 0x24, 4))[0]; n += 1
                row[j] = o
            out.append(row.hex())
    return ' '.join(out)      # bank0/phase0 bank1/phase0 bank0/phase1 bank1/phase1

def run(i, fn, flags, grp, prio):
    mu = D.make(); mu.mem_map(0x00810000, 0x10000)
    st = {'tick': 0, 'stop': None, 'snap': [], 'ev': []}
    mu.mem_write(FAKE, bytes(0x70)); mu.mem_write(FAKE + 2, struct.pack('<H', 0x22)); mu.mem_write(FAKE + 0x28, struct.pack('<H', i))
    mu.mem_write(FAKE + 0x2a, bytes([prio])); mu.mem_write(FAKE + 0x2c, struct.pack('<H', flags)); mu.mem_write(TASKPTR, struct.pack('<I', FAKE))
    if os.environ.get('LEFF_ARG'): mu.mem_write(FAKE + 0x30, struct.pack('<I', int(os.environ['LEFF_ARG'])) * int(os.environ.get('LEFF_NW', 1)))   # caller argument (task+0x30), e.g. the lamp number of the generic effects
    if os.environ.get('LEFF_ARGMEM'): ad, val = os.environ['LEFF_ARGMEM'].split(':'); mu.mem_write(int(ad, 0), struct.pack('<I', int(val, 0)))   # value the caller's pointer argument points to (e.g. ball_save_task's local 62 ticks x seconds)
    def unm(uc, a, ad, sz, v, ud):
        try: uc.mem_map(ad & ~0xfff, 0x1000)
        except UcError: return False
        return True
    mu.hook_add(UC_HOOK_MEM_UNMAPPED, unm)
    if os.environ.get('LEFF_BOOT'):
        sn = D.boot_snapshot(); mu.mem_write(0x34058, sn[0]); mu.mem_write(0x02000000, sn[1]); mu.mem_write(0x01098000, sn[2])
    call(mu, 0x7144, [])
    if grp: call(mu, 0x84cc, [grp, 0x36394, 0xff]); call(mu, 0x86d4, [grp, 0x363a8])
    def snap(): st['snap'].append((st['tick'], composite(mu)))
    snap()
    def sleep(uc, a, sz, ud):
        n = uc.reg_read(UC_ARM_REG_R0); st['tick'] += max(n, 1); snap()
        if st['tick'] > 6000 or len(st['snap']) > 800: st['stop'] = 'cap'; uc.emu_stop(); return
        uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR))
    mu.hook_add(UC_HOOK_CODE, sleep, begin=D.TASK_SLEEP, end=D.TASK_SLEEP)
    def pulse(name):
        def h(uc, ad, sz, ud):   # coil_pulse 0x5e20(coil, ms) / coil_pulse_fn 0x5e70(coil, p2, p3): logged, not run (rom_data/io/coil_pulse_calls.csv)
            st['ev'].append((st['tick'], name, uc.reg_read(UC_ARM_REG_R0), uc.reg_read(UC_ARM_REG_R1), uc.reg_read(UC_ARM_REG_R2)))
            uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR))
        return h
    mu.hook_add(UC_HOOK_CODE, pulse('coil_pulse'), begin=0x5e20, end=0x5e20); mu.hook_add(UC_HOOK_CODE, pulse('coil_pulse_fn'), begin=0x5e70, end=0x5e70)
    for a in D.SOUND: mu.hook_add(UC_HOOK_CODE, lambda uc, ad, sz, ud: uc.reg_write(UC_ARM_REG_PC, uc.reg_read(UC_ARM_REG_LR)), begin=a, end=a)
    mu.hook_add(UC_HOOK_CODE, lambda uc, ad, sz, ud: (st.__setitem__('stop', 'returned'), uc.emu_stop()), begin=0x800000, end=0x800003)
    mu.reg_write(UC_ARM_REG_SP, 0x0080f000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
    try: mu.emu_start(fn, 0x00800000, count=20_000_000)
    except UcError as e: st['stop'] = st['stop'] or 'error:%s' % e
    st['stop'] = st['stop'] or ('returned' if mu.reg_read(UC_ARM_REG_PC) == 0x00800000 else 'cap')
    snap()
    return st

def lamp_matrix_map(out):
    """lamp number n (1..255) -> matrix bit index, from the ROM's own FUN_00007578(n, &idx) (returns 0 when n is not a lamp): rom_data/io/lamp_matrix_map.csv"""
    mu = D.make(); mu.mem_map(0x00810000, 0x10000); rows = []
    for n in range(1, 256):
        mu.mem_write(0x0080e800, bytes(4)); mu.reg_write(UC_ARM_REG_R0, n); mu.reg_write(UC_ARM_REG_R1, 0x0080e800)
        mu.reg_write(UC_ARM_REG_SP, 0x0080e000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
        try: mu.emu_start(0x7578, 0x00800000, count=100000)
        except UcError: continue
        if mu.reg_read(UC_ARM_REG_R0): rows.append((n, struct.unpack('<I', bytes(mu.mem_read(0x0080e800, 4)))[0]))
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['lamp_number', 'matrix_index', 'byte', 'bit_mask', 'source']); [w.writerow([n, k, k >> 3, hex(0x80 >> (k & 7)), 'replay FUN_00007578 0x00007578']) for n, k in rows]
    print(len(rows), 'lamps mapped')

def main():
    if sys.argv[1] == 'map': D.ROM = open(sys.argv[2], 'rb').read(); return lamp_matrix_map(sys.argv[3])
    rom, out = sys.argv[1:3]; D.ROM = open(rom, 'rb').read()
    ids = [int(x) for x in sys.argv[3:]] or range(1, 0xb3)
    summ = []; coils = []
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['leff', 'seq', 'tick', 'lamp_bits_b0p0_b1p0_b0p1_b1p1'])
        for i in ids:
            fn, fl, grp, cg, prio = struct.unpack_from('<IHHHB', D.ROM, LEFF_TABLE + 12 * i)
            if not fn: continue
            st = run(i, fn, fl, grp, prio)
            last = None; k = 0
            for tick, bits in st['snap']:
                if bits != last: w.writerow([i, k, tick, bits]); k += 1; last = bits
            coils += [(i,) + e for e in st['ev']]
            summ.append((i, hex(fn), grp, st['stop'], len(st['snap']), k, st['tick'])); print(summ[-1], flush=True)
    with open(out.replace('.csv', '_coils.csv'), 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['leff', 'tick', 'api', 'r0_coil', 'r1', 'r2']); w.writerows(coils)
    with open(out.replace('.csv', '_summary.csv'), 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['leff', 'fn', 'lamp_group', 'end', 'snapshots', 'distinct_states', 'ticks']); w.writerows(summ)
if __name__ == '__main__': main()
