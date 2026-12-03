# Display-effect starters (from the Ghidra export)

Source: `rom/code/tf_decompiled.c` (regenerated Ghidra export), `rom/rom_data/dmd/deffs.csv` (effect table), `rom_data/function_names_review.csv`.

Four ways an effect is started, all read in the decompile:

1. `deff_start(<constant>,..)` called directly by a rule function (address in the row).
2. Timed-effect wrappers `0x01006350`, `0x01006480`, `0x0100664c` (their first parameter is the effect id; callers pass a constant).
3. Packed words, e.g. the tilt function `0x0001db40` sets `0x90015` (effect 0x15 in the low half) and calls `deff_start(word & 0xffff)`.
4. A variable set to a constant then passed to `deff_start` (e.g. `0x0102e9c0` picks 0x83 or 0x7e).
5. Background entries: nodes registered with `FUN_00017748` / `FUN_00017834` store the effect id at `+0x10` and a condition function; `bg_entry_eval` (0x178b0) starts the effect when the condition is true.

| Effect | Body (ROM) | Started by |
|---|---|---|
| 91 | 0x01022608 | started by (deff_start with constant id found in decompile): 01020074(check_mode_record_score_x_0101fd34_deff_0x5b) |
| 89 | 0x010374dc | started by (deff_start with constant id found in decompile): 010365c4(wizard_mb_hit) |
| 52 | 0x01024524 | started via wrapper: 01024388(FUN_01006350_0x34_0xea6_0x9f) via wrapper 01006350 (loop_deff_start_with_callbacks_param_4_5) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102b330(FUN_0102b330) node 0x35314 condition 0x0102a16c |
| 32 | 0x0103c840 | started by (deff_start with constant id found in decompile): 00018d54(starts_deff_0x1f_0x20) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102d9f4(FUN_0102d9f4) node 0x353a8 condition portal_mb_can_start |
| 36 | 0x0103e460 | started by (deff_start with constant id found in decompile): 0001e328(tournament_compare_player_scores_event_0x33_0x34_0x35_deff_0x23) |
| 86 | 0x010369b0 | started via wrapper: 01036388(FUN_01036388) via wrapper 01006350 (loop_deff_start_with_callbacks_param_4_5) |
| 61 | 0x01029014 | started by (deff_start with constant id found in decompile): 01027b74(optimus_mb_a_hit) |
| 50 | 0x01023c5c | started by (deff_start with constant id found in decompile): 010237ac(deff_0x32_for_award_record) |
| 38 | 0x0100820c | started by (deff_start with constant id found in decompile): 00019668(match_run) |
| 146 | 0x0103267c | started via wrapper: 01032590(FUN_01032590) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 44 | 0x0102de6c | started by (deff_start with constant id found in decompile): 0102db28(lanes_left_hit), 0102e208(lanes_right_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010293bc(FUN_010293bc) node 0x352a0 condition 0x0102805c |
| 149 | 0x0102d3e0 | started via wrapper: 0102d2f0(FUN_0102d2f0) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 67 | 0x0102af98 | started by (deff_start with constant id found in decompile): 01029bf4(optimus_mb_d_hit) |
| 66 | 0x0102ad30 | started by (deff_start with constant id found in decompile): 01029bf4(optimus_mb_d_hit) |
| 63 | 0x0102a1b8 | started via wrapper: 010299dc(FUN_010299dc) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100db24(FUN_0100db24) node 0x34d90 condition 0x0100d004 |
| 60 | 0x01028da0 | started by (deff_start with constant id found in decompile): 01027b74(optimus_mb_a_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100db24(FUN_0100db24) node 0x34d50 condition 0x0100c90c |
| 144 | 0x0102712c | started by (deff_start with constant id found in decompile): 010262f0(optimus_battle_hit) |
| 142 | 0x010269d8 | started by (deff_start with constant id found in decompile): 0102628c(optimus_battle_start) |
| 96 | 0x0101f274 | started via wrapper: 0101e2fc(FUN_0101e2fc) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 100 | 0x0101d768 | started via wrapper: 0101c8d8(FUN_0101c8d8) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 112 | 0x0101be20 | started via wrapper: 0101acc4(FUN_0101acc4) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 116 | 0x0101a104 | started via wrapper: 010190a8(FUN_010190a8) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 92 | 0x010185e0 | started via wrapper: 010177b4(FUN_010177b4) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01031eb4(FUN_01031eb4) node 0x356f4 condition 0x010314ac |
| 104 | 0x01016c24 | started via wrapper: 01015c24(FUN_01015c24) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010232d4(mode_hooks_register_0x3515c_leff_rule_0x35174_events_0x26_0x65_0x1d) node 0x |
| 120 | 0x01013628 | started via wrapper: 01012214(FUN_01012214) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 84 | 0x01011a54 | started via wrapper: 01010148(FUN_01010148) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e), 0101014c(FUN_0101014c) via wrapper 01006480 (loop_deff_with_callbacks_tas / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010378c4(FUN_010378c4) node 0x35a3c condition 0x010363b4 |
| 83 | 0x01011750 | started by (deff_start with constant id found in decompile): 01010174(wizard_side_mode_hit) |
| 75 | 0x0100e890 | started via wrapper: 0100e090(FUN_0100e090) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 69 | 0x0100c9e4 | started via wrapper: 0100c1d4(FUN_0100c1d4) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 154 | 0x0100728c | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01032c48(FUN_01032c48) node 0x3571c condition 0x01032094 |
| 136 | 0x01005648 | started by (deff_start with constant id found in decompile): 0100457c(timer_add_seconds_adj_0x51_cap_90_34c3c) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01013f0c(FUN_01013f0c) node 0x34ef0 condition 0x010121e0 |
| 132 | 0x01004de8 | started via wrapper: 010041f4(FUN_010041f4) via wrapper 01006350 (loop_deff_start_with_callbacks_param_4_5) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101aa58(FUN_0101aa58) node 0x35044 condition 0x01019058 |
| 25 | 0x010014b8 | started by (deff_start with constant id found in decompile): 00019e44(game_start_if_no_task_0x29_0x2a_event_0x1e) |
| 90 | 0x010377a4 | started via wrapper: 01036804(FUN_01036804) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 88 | 0x01037258 | started by (deff_start with constant id found in decompile): 010365c4(wizard_mb_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010378c4(FUN_010378c4) node 0x35a90 condition 0x01036318 |
| 41 | 0x01034424 | started by (deff_start with constant id found in decompile): 01033f54(side_choice_finish_deff_0x29) |
| 40 | 0x01034198 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01024f24(mode_hooks_register_0x351cc_event_0x26_leff_rule) node 0x351cc condition 0x0 |
| 43 | 0x01031d8c | started via wrapper: 0103181c(FUN_0103181c) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 42 | 0x01031aa4 | started by (deff_start with constant id found in decompile): 01031630(skill_shot_top_lane_hit) |
| 125 | 0x01031038 | started by (deff_start with constant id found in decompile): 010309a4(energon_hit) |
| 126 | 0x0102eaec | started via variable assigned a constant then deff_start(var): 0102e9c0(twobank_hit) |
| 47 | 0x0102c678 | started by (deff_start with constant id found in decompile): 0102c624(pops_grow) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010293bc(FUN_010293bc) node 0x352e0 condition 0x010286c4 |
| 68 | 0x0102b18c | started via wrapper: 01029f94(FUN_01029f94) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100fcc0(FUN_0100fcc0) node 0x34dc4 condition 0x0100e7c8 |
| 65 | 0x0102aa70 | started by (deff_start with constant id found in decompile): 01029bf4(optimus_mb_d_hit) |
| 62 | 0x01029218 | started via wrapper: 01027eb0(FUN_01027eb0) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100db24(FUN_0100db24) node 0x34d7c condition 0x0100cee0 |
| 57 | 0x010280bc | started via wrapper: 01027968(FUN_01027968) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 51 | 0x01024080 | **no starter found in the decompile (data table?)** |
| 99 | 0x0101fa48 | started via wrapper: 0101e844(FUN_0101e844) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 98 | 0x0101f6c8 | started by (deff_start with constant id found in decompile): 0101e5d4(mode_award_score_add_25000_by_mask_0x35148) |
| 103 | 0x0101dfb4 | started via wrapper: 0101ce50(FUN_0101ce50) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 102 | 0x0101dc18 | started by (deff_start with constant id found in decompile): 0101cc6c(mode_award_score_add_25000_by_mask_0x350f4) |
| 115 | 0x0101c590 | started via wrapper: 0101b2c0(FUN_0101b2c0) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 114 | 0x0101c208 | started by (deff_start with constant id found in decompile): 0101afbc(mode_award_score_add_25000_by_mask_0x350a8) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101e124(FUN_0101e124) node 0x350dc condition 0x0101c8a4 |
| 119 | 0x0101a8dc | started via wrapper: 0101949c(FUN_0101949c) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 118 | 0x0101a538 | started by (deff_start with constant id found in decompile): 01019294(mode_award_score_add_by_mask_0x3505c) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010175dc(FUN_010175dc) node 0x34fa8 condition 0x01015bf0 |
| 95 | 0x01018d38 | started via wrapper: 01017d30(FUN_01017d30) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01034618(FUN_01034618) node 0x359f0 condition side_choice_running |
| 94 | 0x010189a8 | started by (deff_start with constant id found in decompile): 01017b24(mode_award_score_add_25000_by_mask_0x35010) |
| 107 | 0x01017460 | started via wrapper: 010162d4(FUN_010162d4) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 106 | 0x010170b8 | started by (deff_start with constant id found in decompile): 01015f8c(mode_award_score_add_25000_by_mask_0x34fc0) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01018ea8(FUN_01018ea8) node 0x34ff8 condition 0x01017780 |
| 111 | 0x010158a4 | started via wrapper: 01014908(FUN_01014908) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 110 | 0x0101555c | started by (deff_start with constant id found in decompile): 01014638(mode_award_score_add_by_mask_0x34f6c) / started via wrapper: 01014610(FUN_01014610) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101fbb0(FUN_0101fbb0) node 0x35130 condition 0x0101e2c8 |
| 108 | 0x0101504c | started via wrapper: 010142b0(FUN_010142b0) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 123 | 0x01013d9c | started via wrapper: 01012760(FUN_01012760) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01015a14(FUN_01015a14) node 0x34f40 condition 0x010140f4 |
| 122 | 0x01013a1c | started by (deff_start with constant id found in decompile): 01012508(mode_award_score_add_by_mask_0x34f08) |
| 85 | 0x01011d88 | started via wrapper: 010102f4(FUN_010102f4) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d), 01010304(FUN_01010304) via wrapper 01006480 (loop_deff_with_callbacks_task / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010378c4(FUN_010378c4) node 0x35a50 condition 0x010363b4 |
| 81 | 0x01010544 | started via wrapper: 0100ffc4(FUN_0100ffc4) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 80 | 0x0100fb18 | started via wrapper: 0100e60c(FUN_0100e60c) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01011ed4(FUN_01011ed4) node 0x34e98 condition portal_mb_all_shots_done |
| 79 | 0x0100f958 | started by (deff_start with constant id found in decompile): 0100e29c(megatron_mb_d_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01011ed4(FUN_01011ed4) node 0x34e84 condition 0x01010958 |
| 78 | 0x0100f6dc | started by (deff_start with constant id found in decompile): 0100e29c(megatron_mb_d_hit) |
| 74 | 0x0100d97c | started via wrapper: 0100c780(FUN_0100c780) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 73 | 0x0100d7bc | started by (deff_start with constant id found in decompile): 0100c430(megatron_mb_a_hit) |
| 72 | 0x0100d550 | started by (deff_start with constant id found in decompile): 0100c430(megatron_mb_a_hit) |
| 71 | 0x0100d214 | started by (deff_start with constant id found in decompile): 0100c430(megatron_mb_a_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100fcc0(FUN_0100fcc0) node 0x34e04 condition 0x0100ef30 |
| 140 | 0x0100b7f0 | started via wrapper: 0100b080(FUN_0100b080) via wrapper 01006480 (loop_deff_with_callbacks_task_0x5d_0x7e) |
| 139 | 0x0100b468 | started by (deff_start with constant id found in decompile): 0100af0c(megatron_lock_completion) |
| 138 | 0x0100b2f0 | **no starter found in the decompile (data table?)** |
| 30 | 0x010088b4 | started by (deff_start with constant id found in decompile): 0001b3b8(starts_deff_0x1e_leff_0x13) |
| 28 | 0x010086e8 | started by (deff_start with constant id found in decompile): 0001c360(starts_deff_0x1c_leff_0x11) |
| 20 | 0x01007fa0 | started by (deff_start with constant id found in decompile): 00017b3c(starts_deff_0x14_leff_0xf_audit_0x2b) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010075e8(FUN_010075e8) node 0x34d08 condition 0x01007088 |
| 26 | 0x01007ef4 | started by (deff_start with constant id found in decompile): 00019d30(starts_deff_0x1a_0x13_leff_0x10) |
| 54 | 0x01007d4c | started by (deff_start with constant id found in decompile): 01007b74(if_FUN_00018090_FUN_00018204_0_deff_0x36) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102b330(FUN_0102b330) node 0x35340 condition 0x0102a6e4 |
| 137 | 0x01005910 | started via wrapper: 01004940(FUN_01004940) via wrapper 0100664c (loop_deff_with_param_2_count_task_0x5d) |
| 135 | 0x010054f8 | started by (deff_start with constant id found in decompile): 01004520(add_1000_to_34c38_cap_50000_deff_0x87) |
| 131 | 0x01004ba8 | started by (deff_start with constant id found in decompile): 01004334(flag_3f_set_deff_83_when_010042ec) |
| 48 | 0x01003354 | **no starter found in the decompile (data table?)** |
| 128 | 0x010023e8 | started by (deff_start with constant id found in decompile): 01001a70(bumblebee_letter_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101c700(FUN_0101c700) node 0x3508c condition 0x0101ac90 |
| 4 | 0x0103ee10 | started by (deff_start with constant id found in decompile): 00007028(starts_deff_4) |
| 35 | 0x0103e208 | started by (deff_start with constant id found in decompile): 0001e328(tournament_compare_player_scores_event_0x33_0x34_0x35_deff_0x23) |
| 31 | 0x0103ce90 | started by (deff_start with constant id found in decompile): 00018d54(starts_deff_0x1f_0x20) |
| 148 | 0x01032ba0 | started by (deff_start with constant id found in decompile): 010320a4(award_player_dword_21120ec_deff_0x94_0x93_snd_0x270) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102eff8(FUN_0102eff8) node 0x356ac condition 0x0102e95c |
| 151 | 0x0102d950 | started by (deff_start with constant id found in decompile): 0102c8c8(pop_award) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01002600(mode_hooks_register_param_2_0xffff_variant) node 0x34b64 condition 0x010018b |
| 59 | 0x01028950 | started by (deff_start with constant id found in decompile): 01027b74(optimus_mb_a_hit) |
| 141 | 0x01025f18 | started by (deff_start with constant id found in decompile): 01025de4(optimus_access_hit) |
| 49 | 0x01023b10 | **no starter found in the decompile (data table?)** |
| 77 | 0x0100f3b4 | started by (deff_start with constant id found in decompile): 0100e29c(megatron_mb_d_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01011ed4(FUN_01011ed4) node 0x34e58 condition zuse_qualify_enabled |
| 55 | 0x01008578 | started via wrapper: 010084fc(FUN_010084fc) via wrapper 01006350 (loop_deff_start_with_callbacks_param_4_5) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102b330(FUN_0102b330) node 0x35354 condition 0x0102a808 |
| 53 | 0x01007bb4 | started via wrapper: 01007b14(FUN_01007b14) via wrapper 01006350 (loop_deff_start_with_callbacks_param_4_5) |
| 155 | 0x010071a8 | **no starter found in the decompile (data table?)** |
| 153 | 0x010070a8 | **no starter found in the decompile (data table?)** |
| 129 | 0x01003c5c | started by (deff_start with constant id found in decompile): 010039a0(double_scoring_start) |
| 17 | 0x01000000 | started by (deff_start with constant id found in decompile): 0000f008(test_game_flag_5_or_op) |
| 127 | 0x010018fc | **no starter found in the decompile (data table?)** |
| 130 | 0x01003e14 | **no starter found in the decompile (data table?)** |
| 133 | 0x01004ff4 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01005a74(FUN_01005a74) node 0x34bf4 condition 0x010049fc |
| 134 | 0x01005394 | started by (deff_start with constant id found in decompile): 01004644(queue_push_0x34c40_score_snd_0x28d_deff_0x86) |
| 152 | 0x01006e30 | **no starter found in the decompile (data table?)** |
| 29 | 0x0100887c | started by (deff_start with constant id found in decompile): 0001e028(starts_deff_0x1d_leff_0x12) |
| 56 | 0x01008894 | started via wrapper: 01008658(FUN_01008658) via wrapper 01006350 (loop_deff_start_with_callbacks_param_4_5) |
| 70 | 0x0100cd04 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100db24(FUN_0100db24) node 0x34d64 condition 0x0100cee0, registered in 0100fcc0(FUN_ |
| 76 | 0x0100ebd0 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0100fcc0(FUN_0100fcc0) node 0x34dd8 condition 0x0100ee0c, registered in 01011ed4(FUN_ |
| 82 | 0x010107e8 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01011ed4(FUN_01011ed4) node 0x34e6c condition 0x01010958 |
| 121 | 0x0101376c | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01013f0c(FUN_01013f0c) node 0x34ed8 condition 0x010138d0 |
| 109 | 0x01015184 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01015a14(FUN_01015a14) node 0x34f28 condition 0x010153c0 |
| 105 | 0x01016d7c | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010175dc(FUN_010175dc) node 0x34f90 condition 0x01016f4c |
| 93 | 0x01018720 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01018ea8(FUN_01018ea8) node 0x34fe0 condition 0x01018884 |
| 117 | 0x0101a248 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101aa58(FUN_0101aa58) node 0x3502c condition 0x0101a414 |
| 113 | 0x0101bf60 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101c700(FUN_0101c700) node 0x35074 condition 0x0101c0e4 |
| 101 | 0x0101d8ac | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101e124(FUN_0101e124) node 0x350c4 condition 0x0101da18 |
| 97 | 0x0101f3b4 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0101fbb0(FUN_0101fbb0) node 0x35118 condition 0x0101f5a4 |
| 143 | 0x01026ec0 | **no starter found in the decompile (data table?)** |
| 58 | 0x010283c8 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010293bc(FUN_010293bc) node 0x352b4 condition 0x010285a0 |
| 64 | 0x0102a4e8 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102b330(FUN_0102b330) node 0x35328 condition 0x0102a6e4 |
| 46 | 0x0102d004 | started by (deff_start with constant id found in decompile): 0102c8c8(pop_award) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010293bc(FUN_010293bc) node 0x352cc condition 0x010285a0 |
| 150 | 0x0102d770 | started by (deff_start with constant id found in decompile): 0102c8c8(pop_award) |
| 45 | 0x0102e568 | started by (deff_start with constant id found in decompile): 0102db28(lanes_left_hit), 0102e208(lanes_right_hit) |
| 19 | 0x0102fb8c | started by (deff_start with constant id found in decompile): 00019d30(starts_deff_0x1a_0x13_leff_0x10) |
| 124 | 0x01030b94 | started by (deff_start with constant id found in decompile): 010309a4(energon_hit) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01015a14(FUN_01015a14) node 0x34f54 condition 0x010154dc |
| 145 | 0x01032344 | **no starter found in the decompile (data table?)** |
| 147 | 0x010329c8 | started by (deff_start with constant id found in decompile): 010320a4(award_player_dword_21120ec_deff_0x94_0x93_snd_0x270) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 0102eff8(FUN_0102eff8) node 0x35698 condition 0x0102e95c |
| 87 | 0x01036d50 | background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 010378c4(FUN_010378c4) node 0x35a7c condition 0x01037018, registered in 010378c4(FUN_ |
| 12 | 0x0103c3e8 | started by (deff_start with constant id found in decompile): 010383a8(starts_deff_0xc), 010387ac(fn), 01038b80(fn), 010391a0(fn) |
| 13 | 0x0103c508 | started by (deff_start with constant id found in decompile): 0103b8e0(starts_deff_0xd_audit_0x26) |
| 1 | 0x0103c584 | started by: 00000a84(attract_start) / started via variable assigned a constant then deff_start(var): 0102e9c0(twobank_hit) |
| 14 | 0x0103c6f8 | started by (deff_start with constant id found in decompile): 00026608(sound_op_param_2_flags_local_4_bytes) |
| 11 | 0x0103c714 | started by (deff_start with constant id found in decompile): 0103b5e4(task_ball_search_body) |
| 33 | 0x0103d0e4 | started by (deff_start with constant id found in decompile): 00018c04(starts_deff_0x21_audit_0x10) |
| 27 | 0x0103d1e8 | started by (deff_start with constant id found in decompile): 0001914c(starts_deff_0x1b) |
| 39 | 0x0103d240 | started by (deff_start with constant id found in decompile): 00017f28(starts_deff_0x27) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01023ea0(FUN_01023ea0) node 0x351a0 condition 0x01023a70 |
| 24 | 0x0103dc88 | started by (deff_start with constant id found in decompile): 0001d534(tilt_or_game_abort_event_0x55_0x54_status_0x200) |
| 22 | 0x0103dcf8 | **no starter found in the decompile (data table?)** |
| 21 | 0x0103dcfc | started via wrapper: 0001db40(fn_audit_0x2a) via tilt packed word 0x90015 |
| 23 | 0x0103dd78 | started via wrapper: 0001da8c(award_event_0x68_0x69_deff_leff_snd_limit_adj_0x20) via packed word 0xb0017 |
| 16 | 0x0103de04 | started by (deff_start with constant id found in decompile): 0001a6fc(starts_deff_0x12_audit_0x12_0x27) |
| 18 | 0x0103dff0 | started by (deff_start with constant id found in decompile): 0001a6fc(starts_deff_0x12_audit_0x12_0x27) |
| 37 | 0x0103e980 | started by (deff_start with constant id found in decompile): 0001e328(tournament_compare_player_scores_event_0x33_0x34_0x35_deff_0x23) / background entry:  (bg_entry_eval table via FUN_00017748/17834 +0x10=deff id): registered in 01023ea0(FUN_01023ea0) node 0x3518c condition 0x0102378c |
| 34 | 0x0103ea20 | started by (deff_start with constant id found in decompile): 0001e810(tournament_type_4_start_deff_0x22_status_0x40) |
| 7 | 0x0103ebd0 | started by: 00005630(FUN_00005630) |
| 9 | 0x0103ec9c | **no starter found in the decompile (data table?)** |
| 8 | 0x0103ed5c | **no starter found in the decompile (data table?)** |
| 5 | 0x0103ef30 | started by: 00006ecc(FUN_00006ecc) |
| 6 | 0x0103f3ec | started by (deff_start with constant id found in decompile): 00005604(starts_deff_6) |
| 3 | 0x0103f960 | started by: 0000ed90(FUN_0000ed90) |
| 2 | 0x01040050 | started by: 0000ee1c(FUN_0000ee1c), 0000f2a8(FUN_0000f2a8) |

No starter found for 14 effects: [51, 138, 48, 49, 155, 153, 127, 130, 152, 143, 145, 22, 9, 8].

Update 2026-12-02: six task entries that Ghidra showed as `LAB_` labels (0x01005e44, 0x01005e80, 0x010060f4, 0x0102e1e8, 0x000100e4, 0x00012b00) were created as functions (`rom/rom_data/ghidra_table_entries.txt`, export regenerated, 3,282 functions, 0 bad instruction): none of them starts an effect (sounds, audit clears, an AIC handler). Every `deff_start`, wrapper (`0x01006350/0x01006480/0x0100664c`), registration (`FUN_00017748/00017834`) and packed-word call site passes a constant, so the 14 effects have no static starter in the code. `0x000210d8` (`atoi` ids from a diagnostic console command) can start any effect number, which is the only dynamic path found. They stay open: no reading of a data table is claimed without a code xref.

Update 2026-12-02 (c), the descriptor table and the "default display" bit (hint from the Star Trek session, checked on tf_180). Code: `deff_start_core` [0x00020498] reads the deff descriptor table at 0x040ce7c4 (file offset 0x0ce7c4), 8 bytes per effect, count `DAT_040b45d4` = 156 (ids 1..155): +0 body entry point (task_create type 2, stack 0x300), +4 u16 flags, +6 byte priority. Flag bit 0 means "default display": `deff_start_core` stores the id in `DAT_0003246a` when it starts such an effect (0x00020498, last lines), `deff_stop` [0x00020be4] and `FUN_00020cfc` / `FUN_000208f4` restart `DAT_0003246a` when the current effect ends, and a running default display is the only one a bit-0 effect may preempt. Other flags used by `deff_start_core`: 0x10 (no DMD page pair allocation), 0x20 (queue when param_4 is set), 0x05 (task flag 0x2000 otherwise). Table dump (read from the ROM image with the descriptor layout above, label: code): of the 14 effects without static starter, only **130** (0x1003e14, flags 0x1, priority 1) and **143** (0x1026ec0, flags 0x1, priority 1) are default displays; **51, 138, 48, 49, 155, 153, 127, 152, 22** have flags 0x2 and **145, 9, 8** have flags 0. So the default-display restart explains how 130 and 143 come back after another effect, but not their first start, and says nothing for the other twelve. The 21 default displays of the game are ids 1, 19, 21, 40, 58, 64, 70, 76, 82, 87, 93, 97, 101, 105, 109, 113, 117, 121, 130, 133, 143. Still open: the first start of these effects (data-driven background entries use `bg_entry_eval` [0x000178b0 area], whose entries carry the deff id at +0x10; their table has not been located as data).

## Update 2026-12-02 (d): two of the 14 effects have an empty body

Read in the export (code): `deff_022` at 0x0103dcf8 and `deff_008` at 0x0103ed5c are `void f(void){return;}`. Effects 22 and 8 therefore draw nothing by themselves; whatever shows while they are the active effect is the default display (descriptor bit 0, see update (c)) or what other tasks draw. Their starters are still unknown.

## Update 2026-12-02 (e): more negatives for the 12 unknown starters

Checked in the export and the ROM image (label: code): (1) no deff_start call with a non-literal id other than the ones already listed (0x000178b0, 0x0001da8c, 0x0001db40, 0x0102e9c0, wrappers 0x01006350 / 0x01006480 / 0x0100664c with literal ids); the console command at 0x000210d8 takes an id from text (`atoi`) and only serves a test console. (2) The `FUN_0000b7e4(id)` kills seen near 0x30, 0x31, 0x33, 0x7f, 0x8a, 0x99 are lamp-effect task kills (it matches tasks with flag 0x20 and id at +0x28, the same test as `leff_start` [0x00007c10]), not display-effect kills, so they say nothing about deff 48, 49, 51, 127, 138, 153. (3) The body entry points of the 14 effects appear nowhere else in the ROM as a word, outside the descriptor table (two hits at 0x01c156a0 and 0x0196083c are in the media area, not code). (4) Effects 22 and 8 have empty bodies (update d). The first start of the twelve stays open; the remaining route is a data table holding effect ids, not found yet.

## Update 2026-12-02 (f): effect 130 has a starter (background entry with a callback)

Code: `bg_entry_eval` [0x000178b0] takes the deff id from record +0x10 and lets the callback at +0x14 overwrite it (`(**(code **)(param_1 + 0x14))(&local_e,&local_10)`). `FUN_01003f74` registers the record 0x34bb4 with `FUN_00017834(0x34bb4, 2, FUN_01003ec8, 0, 0, FUN_01003ed8, 0x20, 0, 5)`; the condition is `FUN_01003ec8` and the callback `FUN_01003ed8` [0x01003ed8] sets `*param_1 = 0x82` (deff 130) and `*param_2 = 0x26` (sound). So 130 is started by this background entry when its condition holds, not by a data table. The other callbacks of `FUN_00017834` registrations (`FUN_010068e4`, `FUN_01006970`) set deffs 0x13 / 0x28 / sounds only, none of the others. Remaining without a starter: 51, 138, 48, 49, 155, 153, 127, 152, 143, 145, 22, 9, 8. Checked and negative: every `FUN_00017834` registration in the export (static deff ids 0x85, 0x79, 0x6d, 0x69, 0x5d, 0x75, 0x71, 0x65, 0x61, 0x46, 0x4c, 0x52, 0x3a, 0x40, 0x57), and no caller of the register thunk `FUN_000209c8`.

## Update 2026-12-02 (g): more negatives for the 13 remaining effects

Checked (code, export and ROM image): (1) every call of `deff_start`, `deff_start_core` and the three wrappers has a literal id or the known dynamic cases (`bg_entry_eval` record +0x10 and its callbacks, `FUN_0001da8c`, `tilt`, `FUN_000210d8`, `FUN_0102e9c0` with 0x7e/0x83); `FUN_000209c8` (a thunk to `deff_start_core` with the caller's registers) has no caller and no word-reference in code. (2) No store of the ids 0x30, 0x31, 0x33, 0x7f, 0x8a, 0x8f, 0x91, 0x98, 0x99, 0x9b as a 16-bit field in any function (the `FUN_0105041c` and `_DAT_00034e1c` hits are state numbers and a lamp state, not effect ids). (3) `FUN_0000b7e4(0x30/0x31/0x33/0x7f/0x8a/0x99)` kills lamp-effect tasks (flag 0x20), confirmed from its body. (4) A scan of the data area 0x000c0000..0x00100000 for (deff, leff, sound) triplets and packed words with the 13 ids finds only coordinate and message-number sequences, no table. The first start of 51, 138, 48, 49, 155, 153, 127, 152, 143, 145, 22, 9, 8 is therefore not in static code or data; the remaining route is a run (replay with switch events) that logs `deff_start_core` calls, not done.

## Update 2026-12-02 (h): effects 9, 153, 154 and 155 are started from a switch-sequence code table (Ghidra fixed)

Defect found with a raw scan of the ROM image for branches to `deff_start` [0x000209b4]: five tiny starter functions (`mov r0,#id; mov r1,#0; mov r2,r1; b deff_start`) were not in the export, because nothing calls them: they are only referenced from a data table (the Ghidra rule: table-only entries). Fix: their entries were added to `rom/rom_data/ghidra_table_entries.txt` (0x00005118, 0x01007198, 0x010074f0, 0x0100727c) and named in `rom/tools/ghidra/names_2026-12-02.txt`; export regenerated (3,288 functions, 0 bad instruction).

Code: `FUN_0002bc3c` [0x0002bc3c] (now `cheat_code_switch_sequence_scan`) runs every 4th call, compares the last three entered values (`DAT_00038e44..46`, cleared by `FUN_0002bbdc`) with the 3-byte sequences of the table at 0x040cf0b0 (12 bytes per entry: sequence pointer +0, handler +4, flag +8 bit 0 = allowed outside the service menu `_DAT_00031468 & 0x10`; count `_DAT_040b45e0` = 6) and calls the handler. Entries (file offsets 0x000cf0bc..0x000cf0fc): sequence 06 0e 06 -> 0x00005118 `deff_start(9,0,0); game_flag_set(7)`; 08 04 07 -> 0x00005604 `deff_start(6,0,0)`; 15 16 07 -> 0x01007198 `deff_start(0x99 = 153,0,0)`; 02 01 19 -> 0x010074f0 `deff_start(0x9a = 154,0,0)`; 0d 04 0b -> 0x0100727c `deff_start(0x9b = 155,0,0)`; the first entry has no handler. So the first start of effects 9, 153, 154, 155 is a switch-number code (hidden effects, "bah weep" / "nice to ..."), and 6 was already known. The bytes are press counts, not switch numbers: `FUN_0002bc08` [0x0002bc08] increments the counter `DAT_00038e44[DAT_000338a0]` (three slots; slot index `DAT_000338a0`, advanced by the scan, reset with `FUN_0002bbdc`), and its only caller is the button handler `FUN_00026608` [0x00026608] (the `param_3 == 0` branch of the press, which also calls `deff_stop(0xe)`), so a code is: press N1 times, pause, N2 times, pause, N3 times (for example 6, 14, 6 for effect 9).

Remaining without a starter: 51, 138, 48, 49, 127, 152, 143, 145, 22, 8 (130 found in update f).

## Update 2026-12-02 (i): raw-image check of every call to deff_start; 8 effects with no start anywhere

Method (code, ROM image, independent of the export): every `B`/`BL` of the game and OS code to `deff_start` [0x000209b4], `deff_start_core` [0x00020498] and the wrappers [0x01006350, 0x01006480, 0x0100664c] was listed from the image (105 + 5 + 48 sites) with the id loaded before it. Sites whose id is not a `mov r0,#imm` are all accounted for: the wrappers' own tail calls, `bg_entry_eval` (record id), `FUN_0001da8c` and `tilt` (packed word), the console command `FUN_000210d8`, `FUN_0102e9c0` (0x7e or 0x83), and the table-only starter at 0x00005118. Table-only functions: a scan of the data words that point at code entries missing from the export, with a call to the start functions in their first eight instructions, found only the five cheat-code starters (update h) and 0x0000eeb0 (starts deff 2 and is seeded as well, `rom_data/ghidra_table_entries.txt`). Event handlers that rewrite the packed id of `event_post` 0x57/0x59/0x65/0x68 write only the ids 0x13, 0x28, 0x82 and sounds (no store of 0x30, 0x31, 0x33, 0x7f, 0x8a, 0x8f, 0x91, 0x98).

Result: effects **51, 138, 48, 49, 127, 152, 143, 145** (plus **22, 8**, whose bodies are empty) have a descriptor in the table at 0x040ce7c4 but no code or data path that starts them; the only way the ROM can start them is the test-console command at 0x000210d8. They are unused effects in this ROM version (inferred from the absence of any start path; a running replay of the whole game would only confirm it). 130 (update f) and 9, 153, 154, 155 (update h) are started.
