# Board exceptions to the strict rule: Transformers Pro 1.80 (SAM)

The SAM boards that carry no firmware in the ROM are approved by the owner for every SAM machine: approved by Vincent 2026-11-29 ("comme pour toutes les machines SAM", RTC, RGB boards, USB Vinculum module, DMD / sound / IO boards without firmware in the ROM; project memory). Proof for this ROM: the census of `docs/boards_inventory.md` (no IO window besides the common SAM ones, no code for another CPU, nothing downloaded to a board).

| Board | State | Exception | Approval |
|---|---|---|---|
| `DMD raster (128x32)` | absent: no firmware | Only page RAM 0x01080000 and three registers 0x01100020 / 22 / 24 are written; behaviour of the mixer is hardware (inferred). | approved by Vincent 2026-11-29 |
| `Sound output` | absent: no firmware | Audio is mixed by the main CPU; start register 0x01400000 and a serial volume chip. | approved by Vincent 2026-11-29 |
| `IO power driver board (coils, lamps, switch matrix, GI) and the 12-transistor aux driver board 520-5326-02` | absent: no firmware | Latches 0x02400020-0x02400028 and switch registers 0x01100000-0x0110000a only. | approved by Vincent 2026-11-29 |
| `USB / serial FIFO interface (Vinculum module)` | absent: no firmware | Byte FIFO 0x03000000, service menus only. | approved by Vincent 2026-11-29 |
| `Real-time clock` | absent: no firmware | Serial chip, no code. | approved by Vincent 2026-11-29 |
