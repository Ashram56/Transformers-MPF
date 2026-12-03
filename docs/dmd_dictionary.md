# DMD dictionary of Transformers Pro 1.80 and the detection method

Method common to every SAM game: `knowledge/sam_dmd_detection.md` in Stern-SAM-Decryption; tools `tools/sam_dmd/` there. Goal (owner, 2026-11-30): an LCD controller that replaces the DMD without touching the CPU, and separates the animated content (stored images, clips) from the dynamic content (scores, texts). Tags: **code** (ROM, address cited), **replay** (the ROM's own drawing code run in Unicorn ARM7, never PinMAME), **inferred**.

## Data (code)
| What | Address | Count |
|---|---|---|
| font table (0x14 bytes per entry) | 0x4123478 | 27 fonts (10 masked), 1212 glyphs |
| image directory (u32 = flash bank << 24 | offset) | 0x4123694 | 10212 images, 9877 distinct bitmaps, formats {'0': 1406, '1': 620, '3': 261, '7': 1448, '9': 327, '12': 6150} |
| `text_draw_str` | 0x21878 | pen rule: x' = x + xoff, y' = (y - h) + yoff + 1, advance = w + spacing + xoff |
| `bitmap_draw` | 0x23d28 | image id, page, x, y, palette |
Sizes: 87x32: 7698, 128x32: 693, 17x23: 166, 5x7: 96, 86x32: 96.

Image kinds (`kind` column): {'image': 9612, 'overlay': 588, 'blank': 12}. `overlay` = formats 3 / 9 skip dots: an overlay on the page left by the previous draw, not a standalone picture (a PNG of it with the skipped dots at 0 is not what the screen shows). Glyph offsets are signed.

Files (`rom/rom_data/dmd_dict/`, rebuilt by `python3 tools/sam_dmd/sam_dmd_build_dict.py transformers_pro ROM rom_data/dmd_dict`, the ROM is never committed): `dmd_fonts.csv` (record address, height, spacing, masked, ranges), `dmd_glyphs.csv` (every glyph: record and bitmap address, size, offsets, lit dots, sha1, bitmap hex = the text mask), `dmd_image_dict.csv` (every image: directory entry address, file offset, size, format, content hash, first id with the same content).

## Detection
Stage A (stored images, exact, masked-mixer bits ignored, clipped sprites accepted), stage B (glyphs of every font chained into strings with the ROM's pen rule), stage C (residue: transitions, wipes, palettes): `sam_dmd_detect.py`. Full-screen images (128x32) are matched by hash alone.

