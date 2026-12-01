# Replay of the display effects (tf_180)

`deff_replay.py ROM OUTDIR [ids]` runs each effect function of the ROM's own deff table in Unicorn (ARM7) and records the frames the code shows, its draw calls and its sleeps. Source label: **replay** (knowledge/rom_replay.md in Stern-SAM-Decryption; not a PinMAME capture). Header of the script: what is executed, what is stubbed, the initial state.

Validation (2026-12-01): the dictionary built statically from the ROM (`rom/rom_data/dmd_dict/`) matches `rom_data/dmd/images.csv` for all 10,212 images (width, height, format, file offset); replay frames are drawn by the ROM's own `text_draw_str` 0x00021878 and `bitmap_draw` 0x00023d28 (a "00" score counter and the status panel for effect 19, for instance).

Limits (written next to the data, rule of rom_replay.md):
1. One path per run: factory zeros, no NVRAM, no game state. An effect that animates a value (score count, bonus ladder, ball number) shows only the state it is given; the PinMAME capture of the same effect, taken in play, shows more frames. That difference is the state, not an error: sweep the task words (+0x30...) and the NVRAM values the effect reads to cover more.
2. The state is ours: `task_sleep` 0x0000acfc returns at once (tick = running sum of the sleeps, `max(n,1)`); the flash bank register and the sound start are modelled. No heap initialisation was needed for the effects that returned.
3. No hardware: the mixer rule `(bg & m) | (fg & ~m)` is inferred.
4. Tasks do not interleave (an effect that waits on another task is not followed).

Result of the first full run (2026-12-01, `rom/rom_data/dmd_replay/`, `summary.csv`): 154 effects replayed, 127 returned, 14 stopped by the instruction cap, 10 by the tick cap (3000), 3 by the frame cap, 0 Unicorn errors. Effects 1, 8, 16, 22, 50, 51, 124, 125 show no frame: they start other tasks (`task_create`, e.g. the attract driver of effect 1 and its pages), which this replay does not follow (limit 4); porting the page tasks as the Iron Man replay does is open.

## Lamp effects (`leff_replay.py`)
`rom/rom_data/leff_replay.csv` (+ `_summary.csv`): the 178 leffs of the table at 0x040cfe00 (leff_start 0x00007c10) run as `replay`; one row per change of the composed lamp matrix (bank 0/1 x blink phase, 10 bytes each, bit = 0x80 >> (n & 7) of byte n >> 3). `rom/rom_data/io/lamp_matrix_map.csv`: lamp number -> matrix bit, from the ROM's own FUN_00007578 (80 lamps, agrees with `io/lamps.csv` strobe / bit). First run: 118 returned, 60 stopped by the 6000-tick cap, 0 errors; 151 effects show one state only (a lamp group held on, or arguments the caller stores at task+0x30 that are zero here: limit 1). The 111 `config/shows/lampfx_*.yaml` are still the capture and are not regenerated yet (the replay has no per-lamp colour planes: the MPF show format is a separate step).

## Factory state and attract pages (update)
`deff_replay.py` now starts every run from a **factory state computed by the ROM's own code**: FUN_00023758 0x00023758 (image heap header at 0x01098000) then factory_reset_state FUN_000265e8 0x000265e8 (hstd tables, replay blocks; the same function as Iron Man's 0x2a06c, found by exact body match, `rom_data/function_names_ironman_match.csv`); `DEFF_NOBOOT=1` gives the all-zero state of the first run. `deff_replay.py ROM OUT attract` runs the 39 attract page tasks of the table at 0x30d10 (rounds 1 and 2, +0x30 = round): with the factory state 38 of 78 runs draw a frame (14 with the zero state). The other 40 need a state the factory routine does not give (tournament record, replay levels 2-4, custom message, as on Iron Man): open. The conditions (first column of the table) are not evaluated.
The first full run of the 154 effects (`dmd_replay/deff_NNN`) is the zero state; the durations file adds a second pass.

## Lamp shows from the replay (2026-12-01)
`rom/tools/lamp_shows_replay.py` turns `rom_data/leff_replay.csv` into MPF shows in `mpf_package/config/shows_replay/` (27 effects have lamps of their own in this replay; 151 stop at one state or none because the caller's arguments are zero here, limit above). Colour: both output planes of lamp_compositor_tick 0x73cc = ffffff, one plane = 7f7f7f; 16 ms per tick (inferred). Where both exist, the replay and the old capture shows differ in timing (effect 1: replay holds 96 s of ticks, capture looped at 4819 ms): `config/shows/lampfx_*.yaml` stay the capture (label observed, waiver pending Vincent) until the callers' arguments are replayed.
