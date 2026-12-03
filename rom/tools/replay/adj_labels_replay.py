#!/usr/bin/env python3
"""Replay of the adjustment value formatters of Transformers Pro 1.80 (tf_180): the ROM's own formatter function of each adjustment
(adjustments.csv `formatter`, signature fmt(char *buf, int value) returning buf; they call msg_get and vsprintf) run in Unicorn (ARM7),
factory state (deff_replay.boot_snapshot), source label `replay`. Writes rom_data/settings/adj_labels_replay.csv: adj, value, label (formatter output).
Usage: adj_labels_replay.py ROM adjustments.csv OUT.csv"""
import sys, os, csv, json, struct
from unicorn import *
from unicorn.arm_const import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deff_replay as D

def main():
    rom, adjf, out = sys.argv[1:4]; D.ROM = open(rom, 'rb').read()
    mu = D.make(); mu.mem_map(0x00810000, 0x10000)
    def unm(uc, a, ad, sz, v, ud):
        try: uc.mem_map(ad & ~0xfff, 0x1000)
        except UcError: return False
        return True
    mu.hook_add(UC_HOOK_MEM_UNMAPPED, unm)
    sn = D.boot_snapshot(); mu.mem_write(0x34058, sn[0]); mu.mem_write(0x02000000, sn[1]); mu.mem_write(0x01098000, sn[2])
    BUF = 0x00810000
    rows = []; seen = {}
    for r in csv.DictReader(open(adjf)):
        f = r['formatter']
        if not f.startswith('0x'): continue
        fn = int(f, 16)
        for v in sorted(int(k) for k in json.loads(r['labels'])):
            mu.mem_write(BUF, bytes(64)); mu.reg_write(UC_ARM_REG_R0, BUF); mu.reg_write(UC_ARM_REG_R1, v)
            mu.reg_write(UC_ARM_REG_SP, 0x0080e000); mu.reg_write(UC_ARM_REG_LR, 0x00800000)
            try: mu.emu_start(fn, 0x00800000, count=2_000_000)
            except UcError as e: rows.append((r['adj'], v, 'ERROR %s' % e)); continue
            s = bytes(mu.mem_read(BUF, 64)).split(b'\0')[0].decode('latin1')
            rows.append((r['adj'], v, s))
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n'); w.writerow(['adj', 'value', 'label', 'source']); [w.writerow(list(x) + ['replay of the ROM formatter']) for x in rows]
    print(len(rows), 'labels')
if __name__ == '__main__': main()
