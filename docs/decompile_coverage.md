# Decompile coverage: Transformers Pro 1.80 (tf_180), state 2026-12-01

Source: `rom/code/tf_decompiled.c` (Ghidra 11.4.2, `rom/tools/ghidra/`). Tags: code. This report is the step of the strict rule that checks the decompile for Ghidra defects before anything is read from it (owner, 2026-12-01).

| Measure | Value |
|---|---|
| Functions exported | 3,021 |
| With a name (OS API, leff / deff functions, game helpers) | 483 (of which `leff_NNN` / `deff_NNN`: the 178 + 154 effect entry points) |
| Generic `FUN_xxxxxxxx` | 2,538: no role written; the call graph and the effects' replay reach them, but their role is not documented per function |
| Decompile failures (`decompile failed`) | 0 |
| Entry points with no function (2-3 instruction thunks) | 23 addresses of the attract page table 0x30d10 (e.g. 0x01000aac: `mov r0,#2; mov r1,#0; b 0x01000894`): shared-code entries, their target is decompiled; run by the replay as ROM code |

## Ghidra defects found (the rule: fix Ghidra before reading, not read around them)
| Where | Warning | Cause (code) | Effect |
|---|---|---|---|
| Vectors 0x14, 0x18 (IRQ), 0x1c (FIQ) | "Could not recover jumptable ... Too many branches", "Treating indirect jump as call" | `ldr pc,[pc,#..]` through a RAM handler pointer | handlers are not followed from the vectors; the handlers are reached through their RAM pointers (IO tick FUN_000114b0 0x000114b0) |
| `FUN_0104ef44` 0x0104ef44 | "Control flow encountered bad instruction data", `halt_baddata()` | the call `bl 0x1d8` (thunk to the endless-loop function FUN_000100d0) is followed by literal-pool words (0x104f0dc-0x104f0e8, used by the `ldr r3,[pc,#0x17c]` at 0x104ef58); Ghidra decodes them as code and truncates the flow | the tail of the function (0x104f0ec: `ldr r2,[pc,#0x18]; ldr r3,[r2]; cmp r3,#0; beq 0x104ef74 ...`) is missing from the C: **read the disassembly for it**, the C is incomplete |
| `FUN_0002d24c` 0x0002d24c | "Ignoring partial resolution of indirect" | indirect jump | check the disassembly when reading this function |
| `memcmp` 0x2fd08, `memcpy` 0x2fd48 | "Load size is inaccurate" | byte / word loads on one pointer | cosmetic |
| 642 "Removing unreachable block", 11 "Do nothing block with infinite loop" | | fatal halts and `thunk_FUN_000100d0` loops | expected |

**Fixed 2026-12-01** (Ghidra 11.3.2 headless, `rom/tools/ghidra/FixFn.java`): the literal pool 0x104f0dc-0x104f0eb declared as data and 0x1d8 / 0x100d0 no-return; the function now decompiles whole (`rom/code/FUN_0104ef44_fixed.c`, body 0x104ef44-0x104f117 in three pieces): a loop drawing deffs 0x18d / 0x1bb-0x1be, reading `func_0xe06c`, ending when the counter at 0x104f10c reaches zero, with a no-return call to `thunk_FUN_000100d0` after the deff 0x1be. `tf_decompiled.c` itself is not re-exported (the full setup seeds are not in the repository); this is the only function known incomplete.

## Names found by exact body match with Iron Man (2026-12-01)
`rom/tools/fmatch_c.py` (Iron Man `ghidra/im_arm.c` vs this decompile): 451 exact matches, 425 of them for functions that were generic `FUN_` (for example `factory_reset_state` 0x000265e8, `hstd_reset_all` 0x00018b20, `heap_init`, `adj_reset_one`): `rom/rom_data/function_names_ironman_match.csv`. Names are Iron Man's (read there), the match is by normalised body text (identical bodies); 19 rows give a different name from the current one and need a check. The generic count therefore falls from 2,538 to about 2,113 once these names are applied (`rom/tools/apply_names.py OUT.c` writes the decompile with these names, 376 unambiguous ones, 2,942 references; not committed as a second 2.3 MB copy).

## Names
OS functions were named by matching Tron's decompile (same OS); game functions that matched a Tron game function **keep Tron's name** (for example `zuse_qualify_enabled`, `clu_start_allowed`, `recog_reset_player_at_game_start`, `dbattle_*`, `portal_mb_*`, `arcade_lamp_rule`). Those are **inferred**, not proven, and wrong for Transformers (there is no Zuse or Recognizer here): `docs/flow/` marks them orange. They should be renamed from the Transformers code (rules in `rom/rules/modes/`).

## State
Main CPU: `partiel` in `docs/boards_inventory.md`. To become `complet`: (1) fix `FUN_0104ef44` and re-export; (2) a role for each of the 2,538 generic functions, or a documented reason (unreached); (3) rename the Tron-derived names; (4) per-mode functional diagrams (`docs/functional_diagram.md` has the OS, lifecycle, ball and display / sound diagrams only).

## Open decoding items (2026-12-01, after the replay work)
- **Coil pulse times in play** (`rom_data/io/coils.csv` `mpf_default_pulse_ms` = capture for 17 coils, 13 = ROM coil test time): the ROM's coil driver is a per-coil state machine (descriptor array 0x35b10, 0x28 bytes per coil; start FUN_00002078 -> FUN_00001f10, `coil_pulse` 0x5e20, `coil_pulse_fn` 0x5e70, `coilgroup_pulse` 0x5fd4). Decoded 2026-12-01 (code): `FUN_00002078` (0x2078) stores the time (u16) at +0x18 of the 0x28-byte state; the IO tick FUN_000114b0 (0x11a00 region) decrements it each tick while the coil bit is set (mode 3 = pulse), so the time is in IO-tick units (1 unit = 1 ms, inferred from coil 1: descriptor 0x40, observed 64.4 ms). Coil descriptors (0x040ce3d4 + n x 28): word 0 flags, word 2 start callback (pops 0x1032f08, slings 0x1033094, 0x1033cb0 call `FUN_00002160(coil, 0x40, ...)`), word 4 default time. `rom_data/io/coil_time_from_code.csv` gives the descriptor default and the literal call sites per coil next to the capture value. Differences with the capture (pops 34 vs 64, slings 67, coil 8 202 vs 1000, flashers 65 vs 32) are not explained by the code read so far: the COIL PULSE POWER adjustment path and the caller times of the effects are still open. `rom_data/io/coil_pulse_calls.csv` lists the literal call sites (29 in the effects, units not confirmed). Open.
- **Lamp shows**: 27 of 178 effects regenerated from the replay (`mpf_package/config/shows_replay/`); the 111 capture shows stay until the callers' arguments are replayed.
- **Adjustment labels** (done 2026-12-01): the formatter functions (`fmt(buf, value)`, 0x2aebc, 0x26a8c, 0x2af08, ...) replayed in Unicorn for every value (`rom/tools/replay/adj_labels_replay.py`, `rom_data/settings/adj_labels_replay.csv`, 8,288 labels): equal to the emulator's labels in 8,287 cases; adj 28 value 68 is `INVALID` in the factory state (state-dependent, open).
- **Effects 1, 16, 22, 50, 51, 124, 125** (8 is empty code): need game state (tournament, task words).
- **Main CPU stays `partiel`**: FUN_0104ef44 decompile incomplete (literal pool after `bl 0x1d8`); needs the Ghidra fix before reading.

## Coil pulse gap, what the code says (2026-12-01)
In the IO tick (FUN_000114b0, coil loop at 0x119bc-0x11a3c), a pulse (mode 3) counts down `+0x18` only once the coil's gate byte (+0x2a) is set; the gate is set at once when `DAT_00031500 == 0`, else only when the strobe phase `DAT_00036b18` equals the coil's group byte (`pcVar15[-1]`, `DAT_00036b1c != 0`). `DAT_00031500` is set by the 3-in-a-row match test on the counter `DAT_00031508` against `DAT_0003150c` (+-3), i.e. a synchronisation to a periodic signal measured by the tick. So the in-play pulse length is the descriptor time (64 for the pops and slings) in counted ticks after a synchronisation wait; the 34 / 67 / 65 ms of the capture are the emulator's rendering of that wait and of the tick rate, not a value in the ROM. Consequence: the ROM values to use are the descriptor times of `coil_time_from_code.csv`; the capture values are not ROM data. The synchronisation source (what increments 0x31508) is not traced yet.

Source of the synchronisation (code, FUN_000114b0 0x114b0, lines 16836-16876 of the decompile): every 4th IO tick the input register `*DAT_0003153c` bit 2 is sampled (the line / zero-cross input): `DAT_00031508` counts its rising edges, `DAT_00036b18` counts consecutive samples at the same level; after 1000 samples (4000 ticks) three consecutive equal edge counts (+-3) set `DAT_00031500` (synced). Without a line signal (an emulator that does not drive bit 2) the flag stays 0 and every pulse is armed at once, so the pulse is exactly the descriptor time; on a machine that gives the signal the start waits for the coil's phase. `rom_data/io/coils.csv` `mpf_default_pulse_ms` now holds the descriptor times for the 18 coils that were `observed` (the capture value is kept in `capture_pulse_ms_old`); flippers and motors keep their own rows.
