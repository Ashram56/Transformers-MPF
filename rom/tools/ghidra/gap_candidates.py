#!/usr/bin/env python3
"""Entries of code Ghidra never reached: reads the undefined-run list written by GapReport.java (TF_UNDEF, default undef.txt) and prints,
one per line, the address of every run that starts (within its first 16 bytes) with a frame prologue `stmdb sp!,{..,lr}`.
Append them (and the first address of every line of gaps.txt) to rom/rom_data/ghidra_table_entries.txt, regenerate the export, repeat until empty.
Usage: TF_ROM=tf_180.bin python3 gap_candidates.py"""
import os, struct
d = open(os.environ['TF_ROM'], 'rb').read()
f = lambda a: a if a < 0x30aa0 else 0x40000 + a - 0x01000000
w = lambda a: struct.unpack_from('<I', d, f(a))[0]
for l in open(os.environ.get('TF_UNDEF', 'undef.txt')):
    b, s, e = l.split(); s = int(s, 16); e = int(e, 16)
    if b == 'GAME2': continue              # the data window (images, strings)
    for a in range((s + 3) & ~3, min(e - 3, s + 16), 4):
        x = w(a)
        if (x >> 16) == 0xe92d and x & 0x4000: print('%08x' % a); break
