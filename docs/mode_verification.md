# Mode specs: citation check against the decompile (2026-12-01)

For each `rom/rules/modes/*.md`, every ROM code address it cites (`0x00xxxxxx` / `0x01xxxxxx`) is resolved to the decompiled function that contains it. A cited address that no decompiled function covers is listed: it needs a re-read (the spec says something the decompile does not show at that address). This checks the citation, not the rule text; the rule text is verified mode by mode below.

| Spec | citations | resolved to a function | exact function starts | not resolved |
|---|---|---|---|---|
| allspark_and_energon.md | 64 | 64 | 59 | 0 |
| battles.md | 104 | 103 | 99 | 1 |
| combos_and_multipliers.md | 51 | 51 | 47 | 0 |
| game_flow.md | 77 | 77 | 67 | 0 |
| megatron_multiball.md | 44 | 32 | 28 | 12 |
| optimus_multiball.md | 36 | 28 | 25 | 8 |
| scoring_features.md | 55 | 55 | 51 | 0 |
| shaker.md | 7 | 7 | 6 | 0 |
| wizard_modes.md | 41 | 35 | 34 | 6 |

Unresolved addresses (all in 0x00034xxx-0x00035xxx, which is RAM/state in this ROM (code ends at 0x30aa0), so they are variables, not code: no re-read needed; 0x0003515c idem): battles.md: 0x0003515c; megatron_multiball.md: 0x00034da4 0x00034da8 0x00034dac 0x00034db0 0x00034db4 0x00034dba 0x00034e18 0x00034e1c 0x00034e24 0x00034e28 0x00034e2e 0x00034e30; optimus_multiball.md: 0x000352f8 0x000352fc 0x00035300 0x00035304 0x00035370 0x00035374 0x00035378 0x0003537c; wizard_modes.md: 0x00034eac 0x00034eb4 0x00034ecc 0x00035aa4 0x00035aa8 0x00035aac.

## Verified against the code, rule text

- **shaker.md** (2026-12-01): `shaker` 0x010307a0 (adj 0x60 = 96 nonzero and level <= adj) and `shaker_run` 0x0103070c (pattern 1-3, else error 0xb4; blocked while `DAT_00031468 & 0x310`; no restart while the time left `FUN_00001ecc(8)` >= the pattern time; start `FUN_00002078(8, ms, 0, 0, 0, 1)`) match the text; table 0x040c7620 +4 + 4 x pattern = 200 / 384 / 1,024 ms read from the ROM bytes: match.
- **battles.md, sections 2 to 4.2** (2026-12-01, tables read from the ROM bytes): battle record table 0x040c6e08 (8 x 0x28): bit, abort / running / start functions, started audit 0x59..0x67 step 2, completed function, completed audit, insert lamp (7, 6, 5, 4, 23, 24, 25, 26), wizard item (1, 2, 3, 4, 6, 7, 8, 9) and next index (1, 2, 3, 0, 5, 6, 7, 4) all equal the spec's table, including the side rings. Timer adjustments 72-79 and 42, 65, 66: default and range equal `adjustments.csv` (code table 0x40cb22c..). Difficulty table 0x040c6d3c = pairs (5,5), (5,4), (4,4), (4,3), (4,2): equal. Mode-start shot table 0x040c6d00: masks 1, 2, 4, 8, 0x10 and lamps (13/14, 17/18, 46/45, 32/33, 37/38 Decepticon/Autobot) equal. Not yet re-read in the function bodies: the scoring formula (10,000 + 10,000 x battles_started + 5,000 x hits, cap 75,000) and the per-battle sections 5+.
- **battles.md, mode-start value** [0x0101fd34] read in the decompile: `battles_started_n[p] x 10000 + 10000 + mode_start_hits[p] x 5000`, capped at 75,000 (`74999 < v -> 75000`), player index via `current_player()`, RAM bytes 0x02111f23 + p and 0x02111f1b + p (= the spec's 0x02111f24 + (p-1) and 0x02111f1c + (p-1)): equal.
