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
- **battles.md, Starscream start and timer** (2026-12-01, read in the decompile): start `FUN_0101795c` (0x0101795c): kills tasks 0x9c-0x9d if running, hits (0x3500c) = 0, pattern index (0x313c0) = 0, seconds (0x35018) = `adj_get(0x48)` (adjustment 72), `score_add(100000)` = the start award, run task 0x9c = `FUN_01017824`, also starts a task 0x68 (`FUN_010177b4`, not in the spec: the lamp pattern task), clears game flag 0x13. Timer task `FUN_01017824`: `wait_display_idle(0x138)`, `task_sleep(0x5d)` (93), then 11 x `task_sleep(6)` (66 ticks) restarting the count when `FUN_0100683c` (the pause test) is true; seconds 0 ends the loop, else decremented; at the end kills 0x9d, `FUN_00017650`, `task_sleep(0x7d)` (125 = the grace) then the total `FUN_01017d40`: all equal the spec (`rules/modes/battles.md` 5.0). Added: the pattern index rotates 0-7 each second while ss_left (0x02111e5c + 2(p-1)) < 6 and `FUN_0000febc(0xc)` and (0xd) are both 0 (the lit-shot pattern change), and task 0x68 exists.
- **battles.md 5.1 Starscream** (2026-12-01, decompile + ROM bytes): hit fn `FUN_01017b24` (0x01017b24): run test `FUN_01017794`; shot record `FUN_01017734` = table 0x040c69f8 + 12 x id, **only ids 0-5** (id >= 6, the Bumblebee target, is `error_log(0xba)` and scores nothing: the spec's id 6 does not apply to Starscream); multiplier = 1 or `FUN_01023538` when the record's word 1 is nonzero; unlit = `score_add(25000)` added to the total with no multiplier; lit = `score_add(m x (base + hits x 0x30d4))` (0x30d4 = 12,500), lit bit cleared, hits += 1, shots left (0x02111e5c + 2(p-1)) -= 1, deff 0x5e (94) with value (+0x30), step (+0x34 = 11 - left), last-shot flag (+0x3c), sound index cycling through `snd_call_sample_count(0x181)` samples, pattern index (0x313c0) + 1 mod 8 and `FUN_010177ec` reloads the lit mask from 0x040c6a40; last shot (left was 1): C (0x34fd8 + p-1, stops at 0xff) += 1, `FUN_01035af0(1, 2)` (wizard item 1 = 2), `FUN_010230d0(1)`, end fn `FUN_01017d98`; ends with `FUN_00017650`. Base `FUN_01017924(C)` = min(100000 + C x 0x30d4, 0x7a120 = 500,000). Pattern table bytes 0x040c6a40 = 0x03, 0x06, 0x0c, 0x18, 0x30, 0x18, 0x0c, 0x06. All equal the spec except the id range note above.
- **battles.md 5.2 Shockwave** (decompile): hit fn `FUN_0101e5d4`: same structure as Starscream; lit = `m x (base 0x3514c + hits 0x35144 x 25000)`, unlit `score_add(25000)`; phase 0x313c4: start sets phase 1 and lit mask 1; a lit hit moves phase 1 -> 2 (mask 0x10), 2 -> 3 (mask 0x3f), phase 3: mask = `~hit_shot & 0x3f`; deff 0x62 (98), step 12 - left, sound 0x195; last shot: C (0x35110), wizard item 2, `FUN_010230d0(2)`, end `FUN_0101e8ac`. Base `FUN_0101e3c8(C)`: 0x30d40 (200,000; pointer arithmetic, scale 4: 0x186a x 4 = 25,000 per C) capped at 0x7a120 = 500,000. Equal to the spec.
- **battles.md 5.3 Blackout** (decompile + ROM bytes): hit fn `FUN_0101cc6c`: lit = `m x (base 0x35100 + hits 0x350f0 x 50000)`, unlit 25,000; deff 0x66 (102), sound 0x1ab; last shot: C 0x350bc, `FUN_01035af0(3, 2)`, `FUN_010230d0(4)`, end `FUN_0101ceb8`. Base `FUN_0101ca6c`: 0x30d40 + C x 0x30d4 words x 4 = 50,000 per C, cap 500,000. Group logic `FUN_0101c910`: hits even -> group A (table 0x040c6c1c), hits odd -> group B (0x040c6c28); random start (`random_below(3)`), first element not in used-A (0x350f8) / used-B (0x350fc), added; lit (0x350f4) = the whole used set; when all three are used the set stays full. Tables A = 0x01, 0x02, 0x04; B = 0x08, 0x10, 0x20. Equal to the spec.
- **battles.md 5.4 Devastator** (decompile): hit fn `FUN_01015f8c`: lit = `m x (base 0x34fc8 + hits 0x34fbc x 100000)`, base `FUN_01015d88(C)` = C x 100000 + 100000 capped at 0x7a120; deff 0x6a (106), sound 0x1d1; last shot (left 10 at start): C 0x34f88, `FUN_01035af0(4, 2)`, `FUN_010230d0(8)`, end `FUN_0101633c`. State (0x313b4): after a lit hit in state 1 `FUN_01015cc8` sets rover index 0 and state 2; after a hit in state 2 (rover shot) `FUN_01015ca4` sets lit = 0x20 and state 1, then **timer seconds (0x34fcc) = `adj_get(0x4b)` (reset to the adjustment; kills task 0xa3 and starts the timer task 0xa2)**; the following test `if (secs < adj) secs = adj` can never act, so the spec's "max(current, adj 75)" is really "reset to adj 75" (observed 17 -> 20). Rest equal to the spec.

## Bumblebee (battles.md 5.5), checked in the decompile 2026-12-01

Start FUN_010142dc [0x010142dc], hit FUN_01014638 [0x01014638], end FUN_01014970 [0x01014970], phase-1 task FUN_010141a4 [0x010141a4], decay FUN_01014120 / FUN_01014148, timer extension FUN_0101456c. Label: code.

- Value: start = min(0xb71b0 = 750,000 + 50,000 x C, 0xf4240 = 1,000,000) (C = byte at 0x34f1f + player) [0x010142dc, 0x0101449c]. Step = ((value - 100,000) / 3,000) x 10 - 10 [0x01014120]. Task loop: sleep 3 ticks, if not paused (FUN_0100683c) subtract step, floor 100,000 [0x01014148, 0x010141a4]. Spec confirmed.
- After the value reaches 100,000: sleep 0x2e = 46 ticks, then 0x7d = 125 ticks grace, then total (FUN_01014918) [0x010141a4]. Spec confirmed; phase 1 has no timer.
- Lit hit (phase 1): score = m x value (m from FUN_01023538 only if the shot entry word 1 is non-zero, else 1), shot unlit and saved per player (0x02111e44), deff 0x6e with "7 - lit shots left", jackpot (0x34f74) += score, FUN_010062f0(0x9c) = pause 156 ticks [0x01014638]. Unlit hit: m x 25,000 added to the total. Spec confirmed (the spec line "25,000 x m" for phase 1 is right).
- Phase 1 complete when (mask & 0x7f) == 0: mask = 0x40, phase = 2 (saved at 0x02111e34), task restarted at LAB_0101421c [0x01014638].
- Phase 2: jackpot = 0x30d40 = 200,000 when the battle starts in phase 2, else the sum of phase-1 lit awards (0x34f74 starts 0) [0x010142dc]. Hit on the lit shot: score_add(jackpot), deff 0x6e flag 1, C++ (not at 0xff), FUN_01035af0(6,2), FUN_010230d0(0x10), end FUN_01014970 [0x01014638]. Timer 0x34f7c = adj_get(0x4c) (15 s); extension +5 (or the argument) capped at 15 [0x0101456c]. Spec confirmed.
- Not read from code: the timer task body at LAB_0101421c (not a decompiled function, Ghidra has no function there); the 15 s tick rate stays "inferred".

## Ironhide (battles.md 5.6), checked in the decompile 2026-12-01

Start FUN_0101adc8 [0x0101adc8], hit FUN_0101afbc [0x0101afbc], level pattern FUN_0101ab5c / reset FUN_0101abd0 [0x0101ab5c, 0x0101abd0], base FUN_0101ad90, timer extension FUN_0101af10, end FUN_0101b328. Label: code.

- Base value = 0x30d40 + C x 0xc350 (200,000 + 50,000 C, pointer arithmetic on 4-byte items), capped at 0x7a120 = 500,000 [0x0101ad90]. Hit award = m x (base + hits x 50,000), hits (0x350a4) counted before the increment, kept across level changes [0x0101afbc]. Spec confirmed.
- Unlit hit 25,000 flat, no m, added to the total [0x0101afbc]. Spec confirmed.
- Shots left (0x02111e8c) set to 10 at reset [0x0101abd0]; each lit hit decrements it; the hit where it was 1 completes the battle: C++ (not at 0xff), FUN_01035af0(7,2), FUN_010230d0(0x20), end FUN_0101b328. So completion is the 10th lit hit. The spec's trace line (5 hits, completes) rests on a poked counter, not on a rule.
- Level (0x02111e6c) 1 at reset, pattern = word table 0x040c6b3c[level]; when (mask & 0x3f) == 0: 1 -> 2, 2 -> 3, 3 -> 4, 4 stays 4, new pattern lit, timer task restarted [0x0101afbc, 0x0101ab5c]. Spec confirmed (pattern words themselves: from the spec table, not re-read here).
- Timer: initial adj_get(0x4d) (77); after a level-up the timer becomes max(current, adj 77); extension adds 15 (or the argument), capped 0x5a = 90 [0x0101af10]. The spec's "restarts at max" is confirmed.
- Not read from code: timer task body LAB_0101acfc (no function in Ghidra).

## Mudflap & Skids (battles.md 5.7), checked in the decompile 2026-12-01

Start FUN_01019150 [0x01019150], hit FUN_01019294 [0x01019294], value FUN_010190e0 [0x010190e0], end FUN_01019518, one-ball end portal_mb_down_to_one_ball [0x01019550], revive FUN_01019594 [0x01019594]. Label: code.

- Start: multiball_start(balls in play + 1 or 2, 1, adj_get(0x4e) x 0x3e, 0xbb, 0); on success hits (0x35058) = 0, lit mask 0x3f, total = 100,000, flag 0x1e set, flag 0x1d cleared, started count C++ [0x01019150]. Spec confirmed (ball save adj 78 x 62 ticks).
- Flag 0x14: FUN_01019150 sets flag 0x1e, then tests any_multiball_running [0x01006704], whose first term FUN_01019058 is the test of flag 0x1e (just set); so the result is always true and flag 0x14 is never cleared there. Spec statement confirmed from code (the trace only agrees).
- Value = min(0x30d40 + (hits + C) x 0xc350, 0x7a120) = 200,000 + 50,000 x (hits + C), capped at 500,000, hits incremented before the value is read [0x01019294, 0x010190e0]. Spec confirmed (first hit 250,000 with C = 0).
- Unlit hit 25,000 flat, no m [0x01019294]. Lit hit m x value, mask bit cleared; mask 0 relights 0x3f.
- Shots left (0x02111e64) decrements per lit hit, reset to 0xb = 11 when it reaches 0 [0x01018fac]. Completion only when flag 0x1d is clear and the counter was 1: flag 0x1d set, FUN_01035af0(8,2), FUN_010230d0(0x40) [0x01019294]; the multiball goes on. Spec confirmed.
- End: down to one ball clears flag 0x1e and starts task 0xa9 (LAB_01019504, grace then total FUN_010194ac) [0x01019550]; ADD-A-BALL while 0xa9 runs kills it and sets flag 0x1e again [0x01019594]. Spec confirmed.

## Ratchet (battles.md 5.8), checked in the decompile 2026-12-01

Start FUN_01012318 [0x01012318], hit FUN_01012508 [0x01012508], double shot FUN_01012178 [0x01012178], base FUN_010122e0 [0x010122e0], timer extension FUN_0101245c, end FUN_010127c8. Label: code.

- Base = min(C x 50,000 + 100,000, 0x7a120 = 500,000) [0x010122e0]. Award = (2 if the shot is the double, else 1) x m x (base + hits x 50,000), hits (0x34f04) reset to 0 at start and incremented after the score, so the first hit adds nothing [0x01012508]. Spec confirmed.
- Double shot = Allspark (bit 0x01) when lit, else the first shot of the table 0x040c67d0 (stride 3 words, 6 entries) whose mask bit is lit: the lowest-numbered lit shot; recomputed after every hit [0x01012178]. Spec confirmed.
- Unlit hit 25,000 flat, no m [0x01012508]. Mask 0 -> 0x3f relight. Mask kept per player (0x02111e1c) at start [0x01012318].
- Shots left (0x02111e2c) reset to 0xb = 11 [line 58400]; the hit where it was 1 completes: C++, FUN_01035af0(9,2), FUN_010230d0(0x80), end FUN_010127c8 -> total FUN_01012770 [0x01012508]. Spec confirmed.
- Timer: adj_get(0x4f) (79) at start; extension +15 (or the argument), cap 0x5a = 90 [0x0101245c].
- Not read from code: timer task LAB_0101224c.

## Energon, Allspark and the mystery award (allspark_and_energon.md), checked in the decompile 2026-12-01

Energon hit FUN_010309a4 [0x010309a4], set value FUN_01030934, multiball test FUN_0103096c, bank FUN_0102402c / reset FUN_01023fc8, mystery award FUN_010243b4, bag_weighted_pick [0x0000bae8], bag_run_award [0x0000bc2c]. Label: code.

- Energon: multiball running (any_multiball_running = false in FUN_0103096c) -> leff 0x8b, sound 0x25c, 5,000, no state change, no 0xb0 test. Else if task 0xb0 runs: nothing. Lit target hit again (and not all lit): leff 0x8d, sound 0x25d, 10,000. New target: lit bit, deff 0x7c, leff 0x8c, sound 0x25e, task 0x97, 75,000. Third target (or the mask was already 7): sets++ (stops at 255), reset mask [0x010308a8], value FUN_01030934(sets before the increment) = 0x3d090 + sets x 25,000 = 250,000 + 25,000 x sets, capped 0xb71b0 = 750,000; deff 0x7d, leff 0x8e arg 0x87, sound 0x260, score_add, FUN_0100af0c, bank +1 [0x0102402c], task 0xb0 for 10 ticks [0x010309a4]. Spec confirmed in every row (the 0xb0 debounce only applies outside multiballs).
- Reset at game start: bank 0, last award 0, competition step 9 [0x01023fc8]. Spec confirmed.
- Mystery award: only if the bank > 0 (FUN_01024058); kills task 0x5e, bag_weighted_pick over the list at 0x00030c68, creates task 0x5e (FUN_01024388), runs the award, stores last award (0x02111f48), bank -1 (not below 0), competition step: 0 -> 10 then -1 [0x010243b4]. Spec confirmed.
- bag_weighted_pick: weights stored per item; if the highest weight is below 1000 a random pick weighted by the sum, else the first highest item wins outright (strict "<" keeps the first on a tie) [0x0000bae8]. Spec confirmed.
- Weight rules read: no repeat (weight 0 if item == last award) [0x01024808]; Add-a-Ball weight = base + 1000 only if a multiball runs (FUN_01006760) and flag 0x14 clear, award sets flag 0x14 and notifies the five multiballs [0x01024a20, 0x01024a60]; Add More Time weight = base + 1000 only if a timed mode runs and flag 0x13 clear, award extends all ten timers and sets flag 0x13 [0x01024ad4, 0x01024b14]; Shot Multiplier forced when the competition step is 5 [0x01024d80]. Spec confirmed.
- Correction to the spec: bag_run_award adds the audit only when the award function returns non-zero [0x0000bc2c]; the spec said it always bumps it.
- Not read here: the competition sequence of the other weight functions (inferred in the spec), deff 51 callers (still open).

## Combos (combos_and_multipliers.md section 4), checked in the decompile 2026-12-01

FUN_01002f0c [0x01002f0c] (combo shot), FUN_01002be4 [0x01002be4] (window start), FUN_01002b5c [0x01002b5c] (window task), FUN_01002c7c [0x01002c7c] (value), FUN_01002918 [0x01002918] (best), FUN_01002ac8 [0x01002ac8] (shot table 0x040c5c7c, 6 entries x 3 words). Label: code.

- Value = shot multiplier x (way x 25,000 + 100,000), with way already incremented [0x01002c7c, 0x01002f0c]. Spec confirmed (2-way 150,000).
- No window running (tasks 0x92-0x93 absent, FUN_01002b28): way = 1, no award. Window running and the shot's bit in the mask 0x34b88: way++, combo_total++ (stops at 0xffff), best = way << 16 | multiplier if greater [0x01002918], leff 0x23, audit 0x9a. Spec confirmed. Shot not in the mask: way kept.
- Afterwards tasks 0x92-0x93 are killed; if no multiball (FUN_01002afc = not any_multiball_running) mask = 0x3f, minus the shot when its mask is 1 or 4 (eject, left ramp), ticks = 0x138 = 312, task 0x92 restarted if the mask is not 0 [0x01002f0c]. Spec confirmed.
- Window task: sleeps 7 ticks, subtracts 7 (floor 0); the countdown is held (an extra 7-tick sleep, no subtraction) while FUN_0103a4f0(3) returns 0 [0x01002b5c, 0x01002b40]. Spec says "not counting while it reports the ball held": the polarity (0 = held) is read from the code, the meaning of FUN_0103a4f0(3) itself is not.
- Not confirmed by code: the 124-tick task 0x93 grace. Ghidra's decompile of FUN_01002b5c breaks after the loop (task-switch code merged in); 0x7c appears in it as a task field write but the sleep is not shown. The 124 ticks stay "observed". To fix in Ghidra before relying on it.
- The spec's "no combo starts during a multiball" is read in FUN_01002be4 and FUN_01002f0c (the restart is guarded by FUN_01002afc). Confirmed.

## Bonus and bonus multiplier (combos_and_multipliers.md section 7), checked in the decompile 2026-12-01

FUN_01000eac [0x01000eac], FUN_01000ee0 [0x01000ee0], FUN_01000f00 [0x01000f00], FUN_01000f38 [0x01000f38], FUN_01000f18, FUN_01000e44 [0x01000e44], FUN_01000dfc [0x01000dfc], FUN_01000f68 [0x01000f68], display FUN_01000ffc [0x01000ffc]. Label: code.

- Base = count (0x34b3c + 2(p-1)) x 0x29e (= 670) + held bonus (0x02111ce0 + 4(p-1)) [0x01000eac, 0x01000ee0, 0x01000f00]; total = base x multiplier (byte 0x02111cf0 + (p-1)) [0x01000f38, 0x01000f18]. Spec confirmed.
- Count increment: FUN_01000dfc(n) adds n to the per-player count [0x01000dfc]; "every switch handler" rests on callers (not re-counted here).
- Multiplier: FUN_01000e44(n) adds n, capped at 0x19 = 25 [0x01000e44]. Spec confirmed.
- Bonus Hold: when game flag 0x4b is set and not in the end state (DAT_00031468 & 0x200 == 0), the held bonus is replaced by the full base (count x 670 + held) [0x01000f68]. Spec confirmed.
- Display: sound 0x21 when player_side() == 1, else 0x20, then 0x77, 0x78, the multiplier count-up 2..N (8 frames per step below 6, else 4, sound 0x76), 0x79, then the total with 0x7a [0x01000ffc]. The spec's mapping of 0x21 to Autobot rests on the meaning of player_side() == 1, not re-read here.
- Not re-read here: lanes (section 5), shot multipliers (section 6), whose spec lines still come from the traces plus the earlier code reading; to do next.

## Lanes and shot multipliers (combos_and_multipliers.md sections 5-6), checked in the decompile 2026-12-01

Left lanes FUN_0102db28 [0x0102db28], right lanes FUN_0102e208 [0x0102e208], light multipliers FUN_010236e8 [0x010236e8], shot multiplier FUN_01023538 [0x01023538], display deff 50 [0x01023c5c]. Label: code.

- Lamp not lit: lamp lit, leff 0x61 (left) / 0x64 (right), sound 0x169 / 0x16d, 2,500 (0x9c4). Lamp lit: leff 0x62 / 0x65, sound 0x168 / 0x16c, 1,000. Group complete (FUN_000088d4 test on the group): group cleared, completions (0x02112080 left, 0x02112088 right, +2(p-1), stops at 0xffff) + 1, leff 99 / 0x66, sound 0x16a / 0x16e, 10,000. Spec confirmed. Addition: the right lanes take a flag (param_2) that silences their sounds; the left lanes do not.
- Top-lane remap: switch lamp '3' (0x33) becomes '2' when 0x33 is already lit (left), '4' becomes '1' when 0x34 is lit (right) [0x0102db28, 0x0102e208] (the "51 or 50 if 51 lit" rule of the spec).
- Completion by side: left lanes with player_side() == 2 (Decepticon) and right lanes with player_side() == 1 (Autobot) light the shot multipliers (deff 0x2c); the other side adds 1 to the bonus multiplier (FUN_01000e44(1), cap 25) and starts deff 0x2d with the completions count and the multiplier. Spec confirmed.
- FUN_010236e8: FUN_01023494 returns 2 when some shot is below 2X (then the "multipliers lit" byte 0x02111f3f + p = 1), 3 when all six are at 2X (then task 0xb6 starts, index 0x351c0 = 6, unless it already runs), 0 when it cannot start [0x010236e8]. Spec confirmed.
- FUN_01023538(shot): 3 when task 0xb6 runs and the shot equals 0x351c0 or 0x351c4, else the stored multiplier (table 0x040c6f5c, 5 words per shot, byte per player); an index outside 1-6 logs error 0xb5 and returns 1 [0x01023538]. Spec confirmed.
- deff 50: sound 0x5b at start, leff 0x26, at frame 0x28 sound 0x5c (2X) or 0x5d (3X) [0x01023c5c]. Spec confirmed.
- Not re-read: the lane-change rotation (0x01032d5c, 0x01032dac, 0x0102dd58), the roving 3X task body 0x01023650, the reset 0x01023418.

## Megatron lock (megatron_multiball.md sections 3.1, 4.1, 4.2), checked in the decompile 2026-12-01

Game start FUN_0100ada4 [0x0100ada4], lock state FUN_0100acb4 [0x0100acb4], level up FUN_0100ad70 [0x0100ad70], gate FUN_0100ae6c [0x0100ae6c], completion FUN_0100af0c [0x0100af0c], lock entry FUN_0100b130 [0x0100b130], gate FUN_0100b0b8 [0x0100b0b8]. Label: code.

- Game start: level (0x02111d44 + p-1) = adj_get(0x44) = adj 68 [0x0100ada4]. Need per lock: level 0 -> 0, level 1 -> 1, level n >= 2 -> min(n - 1, 5); count = need; lit = 4 if need is 0 else 0; locked = 0 [0x0100acb4]. Spec confirmed.
- Completion gate: no Megatron A/D (FUN_0100be3c, FUN_0100de78), Optimus A/D (FUN_01027698, FUN_0102970c), All Hail Megatron (FUN_0100ff6c) or wizard multiball (FUN_0103657c), lit == 0 and lit + locked < 4 [0x0100ae6c]. Spec confirmed.
- Completion: count - 1; not zero -> 5,000. Zero: level < 2 -> lit = 4; else count array := need array (4-byte copy, the all-players ROM bug of the spec) and lit + 1; audit 0x74, deff 0x8b (arg: locked), leff 0xa7, sound 0x293, 10,000 [0x0100af0c]. Spec confirmed, including the bug.
- Lock entry: gate FUN_0100b0b8 = same multiball tests and lit != 0; lit - 1; locked + 1 < 4 -> locked++, audit 0x75, task 0x73 (deff "BALL n LOCKED", arg n), 25,000; else start the multiball: player_side() == 1 (Autobot) -> FUN_0100c200, otherwise FUN_0100e0bc [0x0100b130]. Spec confirmed.
- Level up at each multiball start: level + 1 (stops at 0xff), lock state re-derived [0x0100ad70]. Spec confirmed. It also steps two per-player message indexes (0x02111d58: 0x296 -> ... wraps to 0x294 at 0x297; 0x02111d68: 0x297..0x299) and clears 0x02111d78 / 0x02111d88: these (call-out text rotation, set at game start [0x0100ada4] to 0x296 and 0x297 + random(3)) are not in the spec.
- Not re-read here: ball handling FUN_0100a1f8, back door task 0x4f, multiball start bodies FUN_0100c200 / FUN_0100e0bc, the phase logic of A and D (next).

## Megatron multiball, Autobot and Decepticon (megatron_multiball.md sections 4.3, 5, 6), checked in the decompile 2026-12-01

A start FUN_0100c200 [0x0100c200], A hit FUN_0100c430 [0x0100c430], J FUN_0100bf14, DJ FUN_0100bf70, super FUN_0100c024, step FUN_0100c164, phases FUN_0100bf90 / FUN_0100c09c; D start FUN_0100e0bc [0x0100e0bc], D hit FUN_0100e29c [0x0100e29c], values FUN_0100df50 / FUN_0100df8c, phases FUN_0100df98 / FUN_0100e024. Label: code.

- Start (both): multiball_start(4 if none in play else in_play + 3, 0, 0x271 = 625 ticks ball save, 0xbb = 187 grace); task 0x57 for 0x1b2 = 434 ticks; wizard requirement 0 "collected" FUN_01035af0(0,1); level + 1 [0x0100c200, 0x0100e0bc]. A award score_add(0x3d090) = 250,000 (flag 0x25 set, 0x26 cleared, audit 0x76, intro task 0x74); D award 100,000 (flag 0x29 set, 0x2a cleared, audit 0x7a, intro task 0x75). Spec confirmed.
- A jackpot J = min(100,000 x (supers + 1) + 25,000 x M, 0x7a120 = 500,000); DJ = min(2 J, 0xf4240 = 1,000,000); M +1 per jackpot or double, capped 6, and the phase-2 timeout task 0xbd restarted at each [0x0100bf14, 0x0100bf70, 0x0100c164]. Super = max(1,000,000, table 0x040c6438[min(since_super, 3)] x mt_sum / 1000 x 10) [0x0100c024]; mt_sum += every jackpot and double [0x0100bfec]. Spec confirmed.
- A phases: phase 1 (mask 0x40, Megatron lock only): J x mult, jp + 1, audit 0x77, deff 0x47; jp < 10 -> phase 2 (mask 0x3f) else phase 3 (mask 0x40). Phase 2: lit shot, DJ x mult, shot unlit, jp + 1, audit 0x78, deff 0x48; jp > 9 or (mask & 0x7f) == 0 -> phase 3. Phase 3: super, deff 0x49, FUN_01035af0(0,2), supers + 1, state reset (FUN_0100bcc0), jp = 0, mt_sum = 0, since_super = 0, audit 0x79 [0x0100c430]. Spec confirmed.
- D: jackpot value min(100,000 + 25,000 x jp, 0x3d090 = 250,000) x mult on a lit shot; Megatron (mask bit 0x40) pays a flat 100,000 and relights all (mask 0x7f); jp + 1, audit 0x7b, deff 0x4d; jp > 9 -> phase 2 (mask 8, dj = 0). Phase 2 (center lane): 0x7a120 = 500,000 x mult, dj + 1, audit 0x7c, deff 0x4e; dj > 2 -> phase 3 (mask 0x80, Optimus). Phase 3: 1,000,000 x mult, deff 0x4f, FUN_01035af0(0,2), supers + 1, audit 0x7d, reset [0x0100e29c, 0x0100df50, 0x0100df8c, 0x0100df98, 0x0100e024]. Spec confirmed.
- **Correction**: the spec says "D progress always starts fresh". The code restores D's jackpot count, double count, mask and phase from the per-player copies (0x02111e04, 0x02111e0c, 0x02111df4, 0x02111de4) when adj 88 = YES (adj_get(0x58) == 1), exactly like A; only with adj 88 = NO does it reset (FUN_0100dcc0) [0x0100e0bc]. Default is YES, so D progress is kept by default. A differs in one point: a saved phase 2 restarts at phase 1 (FUN_0100bcc0) [0x0100c200]; D has no such case. To be fixed in megatron_multiball.md (section 6 and the adj 88 line).
- Not re-read here: the multiball end (FUN_0100c790, FUN_0100c814, FUN_0100c858), the phase-2 timeout task (FUN_0100c10c), the lock release tasks.

## Optimus battle and multiball (optimus_multiball.md), checked in the decompile 2026-12-01

Access FUN_01025de4 [0x01025de4], battle start FUN_0102628c [0x0102628c], battle hit FUN_010262f0 [0x010262f0], hits needed dbattle_set_hits_needed [0x010261cc], start award dbattle_start_award_value [0x01026240], A start FUN_01027994 [0x01027994], A hit FUN_01027b74 [0x01027b74], J FUN_0102779c, super FUN_01027874, D hit FUN_01029bf4 [0x01029bf4], D J FUN_01029810. Label: code.

- Access (center lane): blocked (FUN_01025d7c false) -> leff 0xa9, sound 0x2a1, 1,000. Hits 1-3: count + 1, 2,500 (0x9c4), deff 0x8d (arg 4 - n and n), leff 0xaa, sound 0x2a3. Hit 4: battle start [0x01025de4]. Spec confirmed.
- Battle start: flag 0x46, hits needed = 2 x level + 1 (8 when above 7), audit 0x6b, 200,000 (0x30d40), deff 0x8e [0x0102628c, 0x010261cc]. Spec confirmed.
- Battle hit (only when dbattle_can_progress): hits left 0 -> start award, battle cleared, level + 1 (stops at 0xff), then FUN_01027994(mult) for player_side() == 1, else FUN_01029a08(mult), the multiplier being FUN_01023538(4) (center lane slot); hits left > 0 -> hits left - 1, deff 0x90 (left + 1, a running index), leff 0xb2, sound 0x2aa [0x010262f0]. Spec confirmed.
- Start award = 2,000,000 + 1,000,000 x byte 0x02111f90 + (p-1), capped 4,000,000 [0x01026240]; that byte is only ever written with 0 (line 71454), so 2,000,000. Spec confirmed.
- A start: balls = 3 or in_play + 2, second argument 1, ball save 0x271, grace 0xbb; adj 0x57 (87) = 1 restores phase, remaining and lit from the per-player copies, else reset + since_super = 0 + sum = 0; award = mult x 250,000; flag 0x14 cleared when no other multiball runs (tested before flag 0x1f is set); flag 0x1f; task 0x71; audit 0x6c; since_super + 1; FUN_01035af0(5,1) [0x01027994]. Spec confirmed.
- J = min(150,000 + 100,000 x supers + 25,000 x byte 0x02111fa7 + (p-1), 500,000) [0x0102779c]. The 25,000 term: the byte is reset (0x01027598) and has an increment function FUN_01027754(n) [0x01027754] with no direct caller in the decompile (it may be reached through a pointer table, not checked); D's twin is byte 0x02111ff7 [0x01029810]. Spec's "never incremented" corrected to "no direct caller".
- A hit: phase 1 lit shot -> lit = this shot only, phase 2, J x mult, deff 0x3b, audit 0x6d; phase 2 -> remaining without the shot, lit = remaining, DJ x mult, deff 0x3c, audit 0x6e; remaining & 0x3f == 0 -> phase 3 (lit 0x40, FUN_010278ec) else phase 1; phase 3 on the lock -> super x mult, deff 0x3d, supers (0x02111fa4) + 1, audit 0x6f, and FUN_01035af0(5,2), reset, sum = 0, since_super = 0 [0x01027b74]. Spec confirmed.
- D hit: phase 1 lit shot -> lit = 0x40 (Optimus only), remaining without the shot, phase 2, J x mult, deff 0x41, audit 0x71; phase 2 on the lit Optimus -> lit = remaining, DJ, deff 0x42, audit 0x72, then phase 3 if remaining & 0x3f == 0 else phase 1; phase 2 on the center lane (mask 8) while not lit: J again, deff 0x41, audit 0x71, no state change (the quirk is real [0x01029bf4]); phase 3 on Optimus: super, deff 0x43, supers (0x02111ff4) + 1, audit 0x73, FUN_01035af0(5,2). Spec confirmed.
- Not re-read: D start FUN_01029a08 body, the end tasks, FUN_01025d7c / FUN_010260d8 gates, the Optimus motor.

## Wizard requirements, All Hail Megatron / Autobots Roll Out, Wizard Multiball (wizard_modes.md), checked in the decompile 2026-12-01

FUN_01035af0 [0x01035af0], FUN_01035db4 [0x01035db4], items_all_collected [0x01035d50], zuse_qualify_enabled [0x0100ff80], side-mode start FUN_0100fff0 [0x0100fff0], side-mode hit FUN_01010174 [0x01010174], value FUN_01010100, wizard gate FUN_010363b4 [0x010363b4], wizard start FUN_010363ec [0x010363ec], wizard hit FUN_010365c4 [0x010365c4], value FUN_01036534. Label: code.

- Requirements: record base 0x0211210c + 4 x p + 16 x r - 4, byte 0 = collected (stops at 255), byte 1 = completed (stops at 255), audit ids from table 0x040c7a1e (+16 r) / 0x040c7a20; collected at count == adj_get(0x53) (adj 83) and flag 0x15 clear -> flag 0x15 and FUN_01007b40 (light extra ball); r >= 11 logs error 200, other op error 0xc9 [0x01035af0]. Spec confirmed.
- Own-side check: Autobot (player_side() == 1) requirements 5-9, otherwise 0-4; qualified when at least 5 have byte 1 != 0 [0x01035db4]. Wizard needs requirements 0-10 all with byte 1 != 0 [0x01035d50]. Spec confirmed.
- Side-mode gate: no multiball, own-side five complete, flag 0x3d clear, no timed mode [0x0100ff80, 0x0100ff58]. Start: six shot counters (table 0x040c66e8, stride 5 words) = 0, super = 0, total = score_add(m x 1,000,000) with m = FUN_01023538(1) (Allspark slot), flags 0x3c and 0x3d set, side-mode count + 1, audit 0x7e, requirement 10 collected and completed, task 0x79 [0x0100fff0]. Spec confirmed.
- Side-mode hit: value = 0x7a120 + 50,000 x (sum of the six counters) = 500,000 + 50,000 x hits so far, times m; counter + 1 up to its max (2); deff 0x53, audit 0x7f; Allspark with all shots done: super = m x ahm_super, task 0x7a, audit 0x80, end FUN_010103c0(1) [0x01010174, 0x01010100]. Spec confirmed.
- Wizard multiball gate: items all collected, no multiball, flag 0x3c clear [0x010363b4]. Start: multiball_start(4 or in_play + 3, 0, 0x3a9 = 937, 0x138 = 312), counters (table 0x040c7acc) = 0, super = 0, flag 0x14 cleared if no other multiball (before flag 0x3e is set), wizard count + 1, wizard reset FUN_01035ad0, flag 0x3d cleared, audit 0x97, total = m x 1,000,000, task 0x7c [0x010363ec]. Spec confirmed.
- Wizard hit: 500,000 + 50,000 x (sum of counters) x m, counter + 1 up to 3, deff 0x58, audit 0x98; Allspark with all counters complete (FUN_01036318): super = m x wmb_super, deff 0x59, audit 0x99, counters and super reset [0x010365c4, 0x01036534]. Spec confirmed.
- Not re-read: side-mode end/total tasks, wizard end (FUN_0103686c, FUN_01036814, FUN_010367c4), the lamp rules; adj 86 (still no adj_get(0x56) call found by the spec).

## Pops, super pops, Bumblebee letters, double and fast scoring (scoring_features.md), checked in the decompile 2026-12-01

Pop award FUN_0102c8c8 [0x0102c8c8] with FUN_0102c804, FUN_0102c878, FUN_0102c8b8; pop task FUN_0102ca30 [0x0102ca30]; grow FUN_0102c56c / FUN_0102c624; super pops FUN_0102d270, FUN_0102d2bc, FUN_0102d31c; Bumblebee FUN_01001a70 [0x01001a70], FUN_010017fc [0x010017fc]; double FUN_010039a0 [0x010039a0]; fast FUN_01004394 [0x01004394], FUN_01004080; 2-bank FUN_0102e88c [0x0102e88c]. Label: code.

- Pop task: pays one queued award per tick; ends after 0x5d = 93 idle ticks and copies the four base values (0x02112054..) over the four current values (0x02112044..) [0x0102ca30]. Spec confirmed (1.51 s).
- Pop award, three branches in this order [0x0102c8c8]: (1) super pops lit (FUN_0102c8b8 = flag 0x4d test): score the super value, hits left - 1 (floor 0), at 0 deff 0x97 and flag 0x4d cleared, else deff 0x96 if not already showing, leff 0x21, sound 0x163; no step. (2) no multiball and flag 0x3c clear (FUN_0102c878 true): sound 0x15b (Autobot) / 0x15c, or 0x15d when double or fast scoring runs (FUN_010038b0 / FUN_01004618); deff 0x2e (46) if not showing; pays the pop value, steps it by +1,000 (cap 20,000). (3) otherwise the same sound and payment but no deff 46 and no step. Spec confirmed, including the multiball case (3).
- Pops grow: base + 1,000 (cap 20,000), value = base, score, audit 0x4a, deff 0x2f [0x0102c56c, 0x0102c624]. Spec confirmed.
- Super pops: value = 50,000 + 10,000 x n, cap 100,000 [0x0102d270]; hits = 50 + 5 n, cap 0x4b = 75 [0x0102d2bc]; n = byte 0x0211207b + p (0x0211207c + p-1) and + 1 at each lighting, flag 0x4d set, task 100, audit 0x9d [0x0102d31c]. Spec confirmed.
- Bumblebee letters: L < 9 scores table 0x040c5c18[L] and L + 1, deff 0x80 (letters); at 9 starts double scoring, completions + 1, then restart letters: completions 1 -> 1, 0 -> 2, 2 -> 0, else 0 [0x01001a70, 0x010017fc]. Spec confirmed ("1 after the first word, 0 after").
- Double scoring: stops a running one (tasks 0xc3-0xc4), seconds = adj_get(0x50) (adj 80), task 0xc3, playfield multiplier 2 (FUN_0001cce0(2)), deff 0x81, leff 0x9c, audit 0x69, flag 0x13 cleared [0x010039a0]. Spec confirmed.
- Fast scoring: seconds = adj_get(0x51) (adj 81), total = score_add(100,000), tasks 0xac-0xae, all-targets value = 10,000 + 5,000 x starts, cap 50,000 (starts = byte 0x02111d2f + p), starts + 1, audit 0x6a, flags 0x13 and 0x3f cleared; groups = 4 plus the bits of disabled 2-bank switches (table 0x040c5da0) [0x01004394, 0x01004080]. Spec confirmed. 2-bank hits needed = 2 x starts + 5, cap 12 [0x0102e88c]. Spec confirmed ("5 + 2 x fs_starts").
- Not re-read: spinner (0x010320a4, 0x010325bc), the double/fast countdown tasks (0x010038dc, 0x01004220), the 2-bank hit handler 0x0102e9c0.

## 2-bank and fast scoring (scoring_features.md section 4.4), checked in the decompile 2026-12-01

FUN_0102e994 [0x0102e994], 2-bank hit FUN_0102e9c0 [0x0102e9c0], FUN_01004520, FUN_01004644 [0x01004644], FUN_0100457c [0x0100457c], FUN_010047b8 [0x010047b8], countdown FUN_01004220 [0x01004220]. Label: code.

- Gate: FUN_0102e994 is true only when no multiball and no timed mode run; false -> leff 0x8f, sound 0x261, 5,000 [0x0102e9c0]. True: debounce task 0xb1 (10 ticks, hits during it are ignored); hits left (byte 0x02112093 + p) == 0 -> start fast scoring (FUN_01004394), starts + 1, re-arm hits (FUN_0102e88c); else hits left - 1, deff 0x83 when the old value was 1 (READY) else 0x7e, argument = new value, leff 0x90, sound 0x263, 75,000. Spec confirmed.
- Every switch handler's call FUN_010047b8 [0x010047b8]: 2-bank group switch (table at FUN_01004050): first hit of each group raises the all-targets value by 1,000 (cap 50,000, deff 0x87, only while fast scoring runs) and plays leff 0x90; both groups (flag bits & 7 == 7): groups re-read, counter 0x02111d34 + 1, time +10 counts via FUN_0100457c(10) (cap 0x5a = 90, deff 0x88, countdown task restarted); then the award FUN_01004644: score_add(fast_value), total, per-player awards counter 0x02111d38 + 1, deff 0x86 unless shown (and no multiball), sound 0x28d, leff 0xa4; queued awards use task 0x5b. Spec confirmed.
- Addition not in the spec: FUN_01004644 also calls FUN_0103070c(1) when adj_get(0x60) > 2 (adj 96); not decoded here.
- Countdown: wait_display_idle(0x138), then 11 x 6 = 66 ticks per count (restarting the 66 when the ball is not free-running, FUN_0100683c), count - 1 until 0, task 0xae killed, 0xfa = 250 ticks, total FUN_01004950 (deff 137) [0x01004220]. Spec confirmed (the "1.07 s" is 66 ticks).
- ADD MORE TIME: adds adj_get(0x51) (or the argument), cap 0x5a, returns the added amount [0x0100457c]. Spec confirmed.

## Skill shots (game_flow.md section 5.1), checked in the decompile 2026-12-01

Arming FUN_01031928 [0x01031928], top-lane arming FUN_01031518 [0x01031518], super arming FUN_0103177c [0x0103177c], top-lane hit FUN_01031630 [0x01031630], super hit FUN_01031848 [0x01031848], values FUN_01031590, FUN_010315e0, FUN_010317cc, cancel FUN_010319f4, flipper shift FUN_0103196c [0x0103196c]. Label: code.

- Arming: serve type 1 cancels (FUN_010319f4); types 3 and 4 arm both skill shots; other types do nothing [0x01031928]. Spec confirmed.
- Lit lane mask (0x3570c) = 2 for an Autobot player, else 1; task 0xb2, flag 0x11 cleared [0x01031518]. Flipper: mask >> 1, 0 -> 2 (toggles with two lanes); flag 0x11 is set (bit in the game-flag word) only when the side choice is not running [0x0103196c]. Spec confirmed.
- Top-lane hit on the lit lane while task 0xb2 runs: flag 0x11 clear (hands free): 350,000 + 25,000 x byte 0x021120d3 + p (0x021120d4 + p-1), cap 0x7a120 = 500,000 [0x010315e0], count + 1; flag set: 0x3d090 + 25,000 x byte 0x021120cf + p (0x021120d0 + p-1) = 250,000 + 25,000 x count, cap 500,000 [0x01031590]; deff 0x2a with the lane and the flag. Either way (lit lane or not) both skill tasks are cancelled [0x01031630]. Spec confirmed.
- Super skill shot: 500,000 + 100,000 x byte 0x021120d7 + p (0x021120d8 + p-1), cap 0xf4240 = 1,000,000; count + 1; deff through task 0x65; both tasks cancelled [0x010317cc, 0x01031848]. Spec confirmed.
- Not re-read: the end-of-skill-shot switch counters (FUN_010313cc, FUN_01031420, FUN_01031470, objects 0x31400 / 0x3140c), and the OS parts of game_flow.md (game start 0x00019c64, ball start 0x00019d30, ball save 0x00017acc, tilt 0x0001da8c, bonus, match, high scores): those are OS code, same family as Tron, with a Ghidra decompile but not yet re-read against the spec.

## Ball save and tilt warnings (game_flow.md sections 2, 5.2), checked in the decompile 2026-12-01

ball_save_arm [0x00017acc], ball_save_task [0x00017a28], ball_save_try [0x00017b3c], FUN_0001da8c [0x0001da8c]. Label: code.

- Ball save: adj_get(0x26) (adj 38) = 0 -> not armed; else task 0x31 with the seconds in its argument; the task counts down seconds x 0x3e (62 ticks per second) in 6-tick steps, holding while FUN_000179dc says the playfield is not valid; at the end it kills task 0x32, stops leff 0xe, and itself sleeps 0xda = 218 ticks (the 3.54 s grace) [0x00017acc, 0x00017a28]. Spec confirmed.
- ball_save_try(n): n != 0 kills tasks 0x37-0x38; n = 1 or 2 (outlane left / right) starts task 0x37 / 0x38 for 0x271 = 625 ticks (10.2 s, an early-save window the spec marks "not traced"); if the save is available (FUN_00017b24; for n != 0 also FUN_0103b4ac) -> FUN_00017be4, deff 0x14, leff 0xf, audit 0x2b [0x00017b3c]. Spec confirmed, window length added.
- Tilt warning: only when FUN_0001da38 (coin door tilt rule, adj 64) allows; if warnings (0x37628) < adj_get(0x20) (adj 32): event 0x68 (message deff/leff/sound), warnings + 1; else tilt() [0x0001da8c]. Spec confirmed (adj 32 = TILT WARNINGS).

## Extra ball and special (game_flow.md section 5.5), checked in the decompile 2026-12-01

FUN_01007b40 [0x01007b40], FUN_01007b74 [0x01007b74], FUN_01008528 [0x01008528], FUN_01008684 [0x01008684]. Label: code.

- Light extra ball: the OS lit counter FUN_000180c8(0); if it accepted, task 0x5f (FUN_01007b14, deff 53) [0x01007b40]. Collect: if FUN_00018090 (lit), OS award FUN_00018204(0), deff 0x36 = 54 [0x01007b74]. Spec confirmed.
- Light special: lamp 0x35 = 53 on, task 0x61 (deff 55); and it keeps a record in NVRAM 0x02102cf8..0x02102d04 (count of lights, not in the spec; plus a checksum word: the 12-byte block 0x02102cf8 is summed by FUN_00001c50 and stored inverted at 0x02102d04; when the state word has bit 0x10 set (no game) the counters at 0x02102cf8 and 0x02102d00 are incremented, else the one at 0x02102cfc) [0x01008528]. Collect: if lamp 53 lit, lamp off, OS special FUN_0001d7a0(0), task 0x62 (deff 56) [0x01008684]. Spec confirmed; NVRAM record added (probably an audit-style counter pair: play vs. demo/attract awards, inferred).

## Battle choice, battle start, mode-start reset (battles.md 4.1, 4.3, 4.4), checked in the decompile 2026-12-01

FUN_010229ec [0x010229ec], FUN_01022cf8 [0x01022cf8], FUN_01022e08 [0x01022e08], clu_start_allowed [0x01022ca8], FUN_0101fe98 [0x0101fe98]. Label: code.

- Choice: from the record index passed in (the next-record field of the current record, +0x24 in the 0x28-byte record of table 0x040c6e08), walk the ring and return the first battle whose bit is not in the started mask (0x02111eac + p-1); if all four were started, a second pass returns the first started battle not in the completed mask (0x02111ebc + p-1); else 0 [0x010229ec]. Spec confirmed.
- Moving the lit battle (pops, Bumblebee target): only when clu_start_allowed; find the record of the current lit bit (0x02111ecc + p-1), set lit = FUN_010229ec(its next index), request a music re-evaluation (DAT_000315fc = 1) [0x01022cf8]. Spec confirmed.
- clu_start_allowed: no multiball (any_multiball_running), no battle running (FUN_01022f64), flag 0x3c not set (FUN_0100ff6c), zuse_qualify_enabled false, FUN_010363b4 false [0x01022ca8]. Spec confirmed.
- Start: for the record of the lit bit, call its start function (record word 3); false -> return 0; started |= bit, mode-start reset, battles_started_n (0x02111f24 + p-1, stops at 0xff) + 1, the record's started audit (word 4, when non-zero) **and** audit 0x58 (generic battle-started counter), wizard item (record word 8) collected FUN_01035af0(item, 1), lit = FUN_010229ec(record word 9) [0x01022e08]. Spec confirmed; the generic audit 0x58 is added to the spec's "audits" line.
- Mode-start reset: N = word from table 0x040c6d3c indexed by FUN_0101fd14 (the difficulty); light N shots walking from shot index 1 up to 4, then 0, taking the first not already lit; lit mask (0x02111eec + p-1) = result, hits (0x02111efc) = 0, 0x02111f0c = 0, byte 0x02111f1b + p = 0, needed (byte 0x02111f1f + p) = 4 [0x0101fe98]. Spec confirmed (needed = 4).

## Task bodies Ghidra did not show (2026-12-01)

Ghidra had no function at the timer-task entry points (they are only referenced as addresses), and in FUN_01002b5c its decompile broke after the loop (a call to FUN_00017650 turned into a branch). Fixed in Ghidra, not read from disassembly (owner rule 2026-12-01): `rom/tools/ghidra/FixTailCalls.java` creates the table-only entries (`rom/rom_data/ghidra_table_entries.txt`) and gives every tail call the CALL_RETURN override; `rom/code/tf_decompiled.c` is regenerated from it (3,276 functions, 0 failures, 0 bad instruction) and every value below is read in it. Label: code.

- `FUN_0000b4b0(id)` [0x0000b4b0] is `task_set_id`: it writes `id` into the first halfword of the **current** task (`*task_current = id`). So "FUN_0000b4b0(0xa3)" in a battle task does not kill anything: it re-tags the running task with the grace id, so that the range tests `task_running_range` / `task_kill_range` still see the battle as running during the grace. (My earlier notes above on Starscream, Bumblebee, Combos and the other battles that say "kills 0x9d / 0xa5 / 0x93" should read "re-tags the current task 0x9d / 0xa5 / 0x93".)
- Bumblebee phase-2 timer, entry 0x0101421c: `wait_display_idle(0x138)`, sleep 0x5d (93), then groups of 11 x sleep 6 (66 ticks, count restarted when the pause test FUN_0100683c is true) decrementing the seconds byte 0x34f7c until 0; then task_set_id(0xa3), FUN_00017650, sleep 0x7d (125), total FUN_01014918, FUN_00017650 [decompile 0x0101421c]. Equal to the spec (timer, 125-tick grace, total).
- Ironhide timer, entry 0x0101acfc: same body on byte 0x350b0, task_set_id(0xa7), total FUN_0101b2d0 [0x0101ad6c-0x0101ad88]. Ratchet timer, entry 0x0101224c: byte 0x34f14, task_set_id(0xab), total FUN_01012770 [0x010122bc-0x010122d8]. Equal to the spec.
- Mudflap & Skids grace, entry 0x01019504: sleep 0x9c (156 ticks), then the total FUN_010194ac unless the state word has 0x310 bits [0x01019504]. The spec says "a short grace": 156 ticks (2.5 s).
- Combo window, FUN_01002b5c [0x01002b5c]: after the countdown reaches 0 the task re-tags itself 0x93, calls FUN_00017650 and **sleeps 0x7d = 125 ticks** [decompile 0x01002b5c]. The spec's 124 is corrected to 125 (it was inferred from a stack write in the broken decompile). The pause polarity is confirmed in the regenerated decompile: FUN_01002b40 true -> sleep 7 and no subtraction.

## End of ball and game over (game_flow.md section 6), checked in the decompile 2026-12-01

FUN_00019e44 [0x00019e44], FUN_0001a144 [0x0001a144]. Label: code.

- End of ball runs only if tasks 0x29 and 0x2a are not running and the state word has no 0x10 (no game). Event 0x1e (veto-able), state |= 4, task_set_id(0x2a), event 0x1d (the game hooks end the modes), audit 8; audits 0x28 / 0x29 (#40 / #41) when the left / right outlane save-window task 0x37 / 0x38 is running; waits up to the stored tick count (0x33324) while FUN_0000b424(0x2000) holds ("total" displays), then while state & 0x100; playfield multiplier = 1 (FUN_0001cce0(1)); if not tilted (state & 0x200 == 0): event 0x14, state |= 1, deff 0x19 (25, the bonus display) waited for, then event 0x16 with the player and score_add_player (the bonus is added only if the event is not vetoed), event 0x15; state & ~1, wait for tasks 0x33-0x34 and FUN_0000febc(2) (replay), FUN_0000d82c, state & 0xfdfd; event 0x1f; state & ~4; next_up() false -> game over, else ball_start() [0x00019e44]. Spec confirmed.
- Game over: event 0x2a, state |= 0x18, high_score_entry, FUN_00019668 (match), event 0x2b, attract_start, state & ~8 [0x0001a144]. Spec confirmed.
- Still not re-read (OS code, same family as Tron): game start 0x00019c64, ball start 0x00019d30, next_up 0x0001abb4, match 0x00019668, high scores 0x00018d54, slam tilt, ball search.

## Game start, ball start, next player (game_flow.md sections 4.1, 4.2, 6.2), checked in the decompile 2026-12-01

game_init [0x00019c64], ball_start [0x00019d30], next_up [0x0001abb4]. Label: code.

- Game start: event 0x2f (veto), state = (state & 0x120) | 0x20, game flag 0xf from the running deff 0x27 (stopped), the OS resets, event 0x2e (game hooks), ball_start [0x00019c64]. Spec confirmed.
- Ball start: event 0x12, kill tasks with flag 0x80, first ball of the player = (ball number == 1 and game flag 9 clear) -> event 0x26 (per-player init), always event 0x11 (per-ball init) and 0x27; flag 9 set (shoot again) -> deff 0x1a with the player in its argument and leff 0x10; deff 0x13 (19, score display); serve_ball(3) [0x00019d30]. Spec confirmed.
- next_up: event 0x47 (veto); shoot-again pending (FUN_00018284) -> flag 9 set, same player; else flag 9 cleared, player + 1; past the number of players (0x02110900) -> player 1 and ball + 1 if it does not exceed the balls per game (FUN_0001aacc); the ball counter reaching 2 calls FUN_000043c8(DAT_00030e9e) (OS, purpose not read here); then the new player is set (0x0001aa74) [0x0001abb4]. Spec confirmed.
- Name fix: 0x0001aa74 is `set_current_player` (stores 1-4 in 0x32438), not `task_set_id` as borrowed from the Tron match; `task_set_id` is 0x0000b4b0 (rom_data/function_names.csv updated).

## Match and ball search (game_flow.md sections 5.3, 5.6), checked in the decompile 2026-12-01

FUN_00019668 [0x00019668], task_ball_search [0x0103b5e4], FUN_0103b89c [0x0103b89c], FUN_0001e810 [0x0001e810]. Label: code.

- Match: runs unless FUN_0001e994(1) is true (tournament) or adj_get(0x1e) (adj 30, match percentage) == 0xb (off); state |= 0x80; a random digit x 10 (0-90) is drawn; the achieved match rate (audit 0xf / audit 0x11, x 100) below adj 30 -> each player whose last two score digits equal the drawn number wins (bit mask, count in 0x31622); otherwise the number is moved by 10 until no player matches; deff 0x26 (38) with the winners mask and the number, waited for; FUN_0001995c (award); state & ~0x80 [0x00019668]. Spec confirmed (deff 38, adj 30).
- Tournament record update after the game (FUN_0001e810) only when the tournament type is 4; deff 0x22 (34) when the player does not qualify; checksum ~sum16 over 0x128 bytes written back [0x0001e810]. Matches the record layout in rom/rom_data (checksum at +0x128).
- Ball search task 0x2b [0x0103b5e4]: waits (6-tick steps) until the search may run; if the counted balls equal the expected count it stops; else at the first pass of each round: event 0xd, deff 0xb, audit 0x25 (37), coil pulses, event 0xc / 0xe; each round waits up to 0x34 = 52 passes of 6 ticks (312 ticks) before the next search; **4 rounds** (round counter 1..4, ends when it passes 4): then game flag 0xb is set if fewer balls are found than expected, deff 0xb stopped. The spec's "5th search" is 4 here (the fifth round never starts; the spec's 10 s first trigger is the start condition FUN_0103a4d0, not re-read). To fix in game_flow.md 5.3: 4 rounds per task start.
- Not re-read: high score entry 0x00018d54, slam tilt, replay.

## Tilt and high score entry (game_flow.md sections 5.4, 5.6), checked in the decompile 2026-12-01

tilt [0x0001db40], high_score_entry [0x00018d54]. Label: code.

- Tilt (when FUN_0001da38 allows): message record 0x00090015 = deff 0x15 (21 TILT), leff 9, sound 0x17; event 0x66, state |= 0x200, audit 0x2a (42), flippers and slings off (FUN_0000d8c4, FUN_00006668, FUN_00003650), kill tasks with flag 0x1000, event 0x65 (modes stop), deff/leff/sound started, FUN_00017c24(0xf) (15, the post-tilt ball search delay: the spec's "15 s"), event 0x67 [0x0001db40]. Spec confirmed.
- High scores: state |= 0x40; for each of the 6 score tables (record stride 0x24 at 0x040cfc48: grand champion and the four high scores, plus one) and each player whose score qualifies (FUN_00018b70 returns the place): the "player n" deff 0x1f (31) once per player, events 0x33-0x36 (hooks), initials entry deff 0x20 (32) with the place and the table; adj_get(0x3c) (adj 60) == 1 selects a 10-character entry (sounds 0x369/0x36a) else 3 characters (0x367/0x368); the score is inserted (FUN_00018c04) [0x00018d54]. Spec confirmed (deffs 31 and 32, 3-character initials by default).
- Not re-read: replay (FUN_0001d7a0 family), the slam-tilt task 0x39, tournament result deffs 34-37 body.

## Slam tilt (game_flow.md section 5.4), checked in the decompile 2026-12-01

Slam tilt handler (the function containing line 26760 of tf_decompiled.c, before FUN_0001d50c) and task FUN_0001d50c [0x0001d50c]. Label: code.

- Handler: ignored while state & 0x100, when the switch is not active (FUN_0000d464) or task 0x39 already runs; event 0x55 (veto), state |= 0x200, FUN_000064f0, FUN_00003650, kill tasks with flag 0x1000, event 0x54, kill tasks 0x3a, create task 0x39, deff 0x18 (24 SLAM TILT), leff 0xc (12), sound 0x18, FUN_00017c24(0xf). Spec confirmed (deff 24, leff 12, sound 0x018).
- Task 0x39: sleep 0xda (218 ticks, 3.5 s), re-tag itself 0x3a, sleep 0x5d (93 ticks), then the no-return call thunk_FUN_000100d0(0) [0x0001d50c]: the machine restarts (the spec's "resets the game"), 311 ticks (5.1 s) after the slam.

## Helper functions read (2026-12-01)

FUN_0100683c [0x0100683c] = timers paused (true when the display-pause test holds, or task 0x59 runs); FUN_010062f0 [0x010062f0] starts task 0x59 (the 156-tick battle-timer pause) or keeps the larger of the pending and new value; FUN_00017650 [0x00017650] sets the music-refresh word 0x315fc; FUN_01023494 [0x01023494] counts shots whose multiplier is below max (2 when some can be raised, 3 when all are at max and the roving 3X is not running); FUN_0103a4f0(n) [0x0103a4f0] = task 0x18 + n is **not** running. Names added to rom_data/function_names_review.csv.

Correction to the combo window note: the countdown is held while FUN_0103a4f0(3) returns 0, i.e. while task 0x1b **is** running (FUN_01002b40 = that test negated and the loop sleeps while it is true). What task 0x1b is (a ball-in-device or display hold) is not yet read; the spec's "ball held" stays inferred.

## Task 0x1b = ball-device handler of device 3 (2026-12-01)

FUN_0103a2c0 [0x0103a2c0] (set how many balls device n keeps) creates the device handler task with id 0x18 + n (n < 5) running FUN_01039db4, stores the device index and kind in it, and logs error 0x50 / 0x5f for a bad index / kind; FUN_0103a4d0 [0x0103a4d0] is true when no task 0x18-0x27 runs; FUN_0103a4f0(n) [0x0103a4f0] is true when device n's task is not running. The device table is at 0x040d17fc, 5 records of 0x24 bytes (descriptors at 0x040d1768 / 1784 / 17a4 / 17c0 / 17dc). Device 3's descriptor starts with the value 3 = coil 3 MEGATRON LOCKUP (rom_data/io/coils.csv); `FUN_0103a2c0(4, 0)` called at the Megatron multiball starts [0x0100c200, 0x0100e0bc] sets device 4 (whose descriptor lists switches 0x26-0x2a = 38-42).

So the combo window countdown is held while the ball-device task of device 3 runs [0x01002b40 = not FUN_0103a4f0(3)]: a ball being handled by the Megatron lock / eject device. The spec's "ball held" is right in kind; which of devices 3 and 4 is the physical lock versus its kicker is inferred from the coil number, not from a device name in the code.

## Attract page 34: logo scroll (code, 2026-12-01)

`attr_page_logo_scroll` 0x010001e4 (decompile line 44825): `FUN_0001fb78`, then for y = 0x20 down to -0x52 (116 frames in the replay): `dmd_page_alloc`, `FUN_0001fd04(0xff)` (clear), `bitmap_draw2(0x59a, page, x = 0, y)` (bitmap id 0x59a at the scrolling row), `dmd_show_pages`, `task_sleep(2)`. So page 34 is the logo bitmap 0x59a scrolling up one row per 2 ticks over 116 frames (232 ticks); the 116 flips seen in the replay are these frames. No state gate. The earlier replay logged no draw because `bitmap_draw2` 0x00023c7c calls `bitmap_blit_masked` 0x00023a98, not the hooked `bitmap_draw` 0x23d28; with 0x23c7c hooked too (`deff_replay.py`), page 34 logs 116 draws of image 1434 (0x59a) at x 0, y 32 down to -83, every 2 ticks, 116 flips, 232 ticks (`rom_data/dmd_replay_tournament/deff_001/page_34_r*/draws.csv`, replay).
