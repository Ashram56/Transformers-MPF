# Provenance of the extracted data (STRICT RULE point 4), state 2026-12-01

Audit by `tools/strict_rule/check_strict_rule.py` (Stern-SAM-Decryption) and a reading of `rom/README.md`. **No PinMAME waiver exists** (`docs/pinmame_waivers.md` is absent), so everything in the "capture" column is out of the rule until it is replaced or the owner approves it.

| Data | Where | Source today | Status | Replacement |
|---|---|---|---|---|
| Images, fonts, sample directory, switch / coil / lamp / adjustment / audit tables, deff and leff tables | `rom/rom_data/` | code (read from the ROM tables, decompile) | conforming | none |
| DMD dictionary (fonts, glyphs, images with kind overlay / blank) | `rom/rom_data/dmd_dict/` | code (`tools/sam_dmd/` of Stern-SAM-Decryption, ROM tables) | conforming; matches `rom_data/dmd/images.csv` for all 10,212 images | none |
| Display effects: frames, durations | `rom/mpf_package/media/dmd/deffs/deff_NNN/` (153 `timing.json`, frames, gifs) | **capture**: libpinmame with an ARM hook, effects started by `deff_start(id)` | out of the rule | `rom/rom_data/dmd_replay/` (154 effects, 127 returned, 14 instruction cap, 10 tick cap, 3 frame cap, 0 errors; replay, `rom/tools/replay/deff_replay.py`); state sweeps needed for effects that animate a value |
| Lamp shows `lampfx_NNN.yaml` (111) | `rom/mpf_package/config/shows/` | **capture** (`rom/tools/emu/lfx.cpp`, leff_start injected) | out of the rule | replay of the leff functions (not ported yet) |
| Coil pulse / ball-search / hold times | `rom/rom_data/io/coil_timing.csv`, `coils.csv` | **capture** ("measured from the solenoid register writes in the emulator", "observed in play") | out of the rule | read the coil descriptors and the pulse routine in the decompile; replay of the coil driver |
| Factory defaults of the 98 adjustments | `rom/rom_data/settings/adjustments.csv`, `config/settings.yaml` | **capture** (formatter run in the emulator, "observed") for the printed values; the table itself is code | partly | the default values are in the adjustment table (code); recheck each against the table |
| Reference traces, trace checks | `rom/rules/traces/`, `tests/test_traces.py` | **capture** (`rom/tools/trace`, libpinmame) | allowed to confirm, not to source | keep as confirmation only |
| `rom/mpf_package/media/rom_images_all.zip` (16.9 MB of ROM images) | public repository | ROM-derived | flagged by the checker (rule: no ROM archive in a repository without `docs/rom_exceptions.md` approved by Vincent) | owner decision needed: remove, or approve |

Other open points: `docs/functional_diagram.md` (or `docs/flow/`) does not exist while `game/` has code (rule 5); the main CPU row of `docs/boards_inventory.md` is `partiel`.

## Update 2026-12-01 (later)
- `rom/rom_data/dmd_replay/`: 154 effects + 39 attract pages x 2 rounds replayed; `rom/rom_data/dmd_durations.csv` (method D, replay; see header of `deff_replay.py`) and `rom/rom_data/dmd_tick.csv`.
- `rom/rom_data/leff_replay.csv`, `io/lamp_matrix_map.csv`: lamp effects replayed; the 111 `lampfx_*.yaml` stay the capture until a converter from the replay matrix to MPF shows exists.
- `rom/rom_data/settings/adjustments.csv`: the `tag` column now says what is code: defaults, ranges and steps come from the table record (97 of 98 equal `default_table`; the language default 1 for the USA comes from the country preset, still observed). 53 rows keep labels that were formatted by the emulator.
- `rom/rom_data/io/coil_pulse_calls.csv`: the 121 call sites of `coil_pulse` / `coil_pulse_fn` / `coilgroup_pulse` in the decompile with their time argument (29 have literal coil and time; the others take the coil from a table). Pulse times in play still need the switch / coil tables read from the code and the `FUN_00002078` conversion (ms to IO ticks, scaled by the COIL PULSE POWER adjustment): open. `coil_timing.csv` and the `mpf_default_*` columns of `coils.csv` stay the capture until then.
- `rom/rom_data/function_names.csv`: origin of each function name (21 game names are Tron-derived and wrong for this ROM).

## Update 2026-12-02: captures replaced by the replay
`media/dmd/deffs/deff_NNN/{timing.json,frames/}` are now generated from `rom_data/dmd_replay/` by `rom/tools/deff_timing_replay.py` (source `replay`), `config/shows/lampfx_NNN.yaml` and `io/lamp_effects.csv` from `leff_replay.csv` / `leff_replay_coils.csv`. The capture versions are archived in `rom/captures/` (confirm-only). `tools/check_strict_rule.py` passes except the two open items: the main CPU board is `partiel` and `rom_images_all.zip` awaits Vincent. Not yet re-checked against the game: the MPF tests that need the generated media (skipped without setup); `scripts/gen_media.py` runs (145 effects).
