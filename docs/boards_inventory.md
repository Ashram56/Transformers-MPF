# Boards inventory: Transformers Pro 1.80 (Stern 2011, SAM), ROM tf_180 (STRICT RULE: DECOMPILE EVERYTHING)

States: `complet` / `partiel` / `absent`. State at 2026-12-01. Tags: code / observed / inferred / external.
Owner-supplied file: `tf_180.bin` (30,560,052 bytes, SHA1 `62e1328e8462680694157aca266055d57347e904`), the single flash image of the SAM CPU board (OS, game code, data, graphics, audio). Never committed.

Step zero (2026-12-01, tag code): a census of the literal pools of the OS (file 0x0-0x34057) and of the game code (file 0x40000-0xaf08f, loaded at 0x01000000) lists every address the ROM can reach in the IO windows. The windows found are the same as on Iron Man, Spider-Man VE and Star Trek LE (same SAM CPU board, owner 2026-11-29): DMD page RAM 0x01080000 and page registers 0x01100020 / 0x01100022 / 0x01100024; switch registers 0x01100000-0x0110000a; IO latches 0x02400020-0x02400028; flash bank register 0x02580000 (read back 0x01180000); USB FIFO 0x03000000; reset latch 0x02f00000 / 0x02f80000; sound start 0x01400000. No other window and no code for another CPU: the ROM downloads nothing to any board. The only data that leaves the main CPU toward a board is register writes.

| Board | CPU / MCU | ROM file(s) | Decompile state | Where | Open |
|---|---|---|---|---|---|
| Main CPU (SAM CPU board: OS, game rules, DMD draw, sound mixer, IO ticks) | Atmel AT91 ARM7TDMI | `tf_180.bin` (OS 0x0-0x34057, game code file 0x40000 -> 0x01000000, data / graphics / audio from 0x04000000) | partiel | Ghidra 11.4.2 decompile `rom/code/tf_decompiled.c` (3,000+ functions, OS API and deff / leff functions named), `rom/tools/ghidra/`; why partiel: no coverage report and no per-mode functional diagram yet | coverage report (functions without role), functional diagram (`docs/functional_diagram.md`), re-source every capture-based table (see [rom_sources.md](rom_sources.md)) |
| DMD raster (128x32) | none: CPLDs, no firmware | none | absent (no firmware) | 30 pages x 0x1000 at 0x01080000, registers 0x01100020 / 22 / 24, flip `dmd_show_pages` 0x00020134, `dmd_flip` 0x000201bc | none from the code |
| Sound output | none: the main CPU mixes ADPCM streams from flash; volume chip on a serial link | none | absent (no firmware) | start 0x01400000, `snd_start_sample` 0x00024ae4, 668 samples in `rom/rom_data/sound/` | the mixer routine is not documented yet |
| IO power driver board (coils, lamps, switch matrix, GI) and the 12-transistor aux driver board 520-5326-02 | none (discrete logic) | none | absent (no firmware) | latches 0x02400020-0x02400028 | none from the code |
| USB / serial FIFO interface (Vinculum module) | none in the ROM | none | absent (no firmware) | 0x03000000 | stream content not decoded (service menus only) |
| Real-time clock | none (chip on a serial link) | none | absent (no firmware) | CPU board | none |

Rule: a board that is not `complet` blocks the rules that depend on it. The rows without firmware are the SAM exceptions approved by the owner for every SAM machine (Vincent, 2026-11-29: "comme pour toutes les machines SAM", project memory); the Iron Man proof method is `docs/boards/` in Iron-Man-Vault. **The main CPU row is `partiel`** until the coverage report and the diagram exist: this blocks agent C's new rules (see CLAUDE.md rule 5).
