# PinMAME / capture waivers

No waiver is granted and none is needed for the data below: the capture-derived files were replaced by the ROM replay (owner, 2026-12-01).

| Was a capture | Now | Capture copy (confirm-only, skipped by the check, never read by the game) |
|---|---|---|
| `media/dmd/deffs/deff_NNN/timing.json`, frames, gifs (153) | `rom/tools/deff_timing_replay.py` from `rom_data/dmd_replay/` (154 effects) | `rom/captures/deffs_capture/` |
| `config/shows/lampfx_NNN.yaml` (111) | `rom/tools/lamp_shows_replay.py` + `lamp_effects_to_replay.py` (88 shows, lamps and coil pulses) | `rom/captures/shows_capture/` |

Limits of the replay (docs in `rom/tools/replay/README.md`): one path per run (factory state), so effects that animate game state show the state they are given: against the capture, effects 1, 16, 46, 50, 51, 134 show fewer frames (see `rom_data/dmd_replay_words/`, `dmd_replay_tournament/` for runs with test inputs) and the lamp effects that read caller arguments or game state show no lamp change. Closing them is replay work (caller states), not a capture.
