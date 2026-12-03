# Mode diagram: wizard_modes

**Visual diagram: [mode_wizard_modes.svg](mode_wizard_modes.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 99 nodes (37 roots = functions containing the addresses cited by `rom/rules/modes/wizard_modes.md`), 135 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n0002fef0["vsprintf\n0x0002fef0"]:::root
  n01002f0c["combo_shot\n0x01002f0c"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n010067bc["any_timed_mode_running\n0x010067bc"]:::root
  n01007b40["start_task_0x5f_when_000180c8\n0x01007b40"]:::root
  n0100a788["mode_switch_case_2_status_0x310_audit_0x45_init_chain\n0x0100a788"]:::root
  n0100bd1c["clear_34dba_player_u16_2111dd4\n0x0100bd1c"]:::root
  n0100dcc0["shot_mask_state_init_group_1de4\n0x0100dcc0"]:::root
  n0100ff58["game_flag_0x3d_test\n0x0100ff58"]:::root
  n0100ff80["side_mode_gate\n0x0100ff80"]:::root
  n0100fff0["wizard_side_mode_start\n0x0100fff0"]:::root
  n01010100["value_500000_plus_50000_sum_bytes_of_6_records_040c66e8\n0x01010100"]:::root
  n01010174["wizard_side_mode_hit\n0x01010174"]:::root
  n01010330["start_task_0x8f_or_0x7b_arg_00034ecc_unless_attract\n0x01010330"]:::root
  n010103c0["flag_0x3c_clear_start_01010330_arg_if_0100ff6c\n0x010103c0"]:::root
  n010103f8["flag_0x3c_clear_call_01010330_if_0100ff6c\n0x010103f8"]:::root
  n01010544["deff_081_body_leff_0x4e\n0x01010544"]:::root
  n01010958["gated_by_task_0x79_deff_0x51_of_0100ff6c\n0x01010958"]:::root
  n01022b88["battles_end_by_mask\n0x01022b88"]:::root
  n01024a60["multiball_start_with_flag_0x14\n0x01024a60"]:::root
  n01027510["shot_mask_state_init_group_1fc0\n0x01027510"]:::root
  n01029558["shot_mask_state_init_group_2010\n0x01029558"]:::root
  n010359f4["per_player_loop_11_records_0x0211210c_init_mode_chain\n0x010359f4"]:::root
  n01035ad0["call_010359f4_for_1_and_2\n0x01035ad0"]:::root
  n01035af0["wizard_requirement_set\n0x01035af0"]:::root
  n01035d50["wizard_requirements_all_collected\n0x01035d50"]:::root
  n01035db4["wizard_side_five_done\n0x01035db4"]:::root
  n01036318["wizard_all_six_counters_reached\n0x01036318"]:::root
  n010363b4["wizard_multiball_gate\n0x010363b4"]:::root
  n010363ec["wizard_mb_start\n0x010363ec"]:::root
  n01036534["wizard_multiball_total_value\n0x01036534"]:::root
  n010365c4["wizard_mb_hit\n0x010365c4"]:::root
  n010367c4["wizard_task_0xc5_stop_set_flag_3e\n0x010367c4"]:::root
  n01036814["start_task_0x90_with_DAT_00035aa8\n0x01036814"]:::root
  n0103686c["flag_3e_end_when_01036590\n0x0103686c"]:::root
  n01037018["gated_by_task_0x7c_deff_0x56_of_0103657c\n0x01037018"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n0002c75c["sdivmod64_a\n0x0002c75c"]:::gen
  n0002c124["sdivmod64_b\n0x0002c124"]:::gen
  n0002d24c["udivmod64\n0x0002d24c"]:::gen
  n01002ac8["table_c5c7c_record\n0x01002ac8"]:::gen
  n01002b28["tasks_0x92_to_0x93_running\n0x01002b28"]:::gen
  n01023538["shot_multiplier_get\n0x01023538"]:::gen
  n0001aa40["current_player\n0x0001aa40"]:::named
  n0001caf0["score_add\n0x0001caf0"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n0000aa04["task_create\n0x0000aa04"]:::named
  n01019058["game_flag_0x1e_test\n0x01019058"]:::gen
  n01027698["game_flag_0x1f_test\n0x01027698"]:::gen
  n0102970c["game_flag_0x22_test\n0x0102970c"]:::gen
  n01017780["task_0x9c_running\n0x01017780"]:::gen
  n0101e2c8["task_0x9e_running\n0x0101e2c8"]:::gen
  n0101c8a4["task_0xa0_running\n0x0101c8a4"]:::gen
  n000180c8["stat_counter_increment\n0x000180c8"]:::gen
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n010237ac["deff_0x32_for_award_record\n0x010237ac"]:::gen
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n0100bcc0["shot_mask_state_init_group_1db4\n0x0100bcc0"]:::gen
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n0100ff6c["game_flag_0x3c_test\n0x0100ff6c"]:::gen
  n0100feb4["record_accessor_0c66e0_x6\n0x0100feb4"]:::gen
  n0100fee8["allspark_all_six_counters_reached\n0x0100fee8"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n0000aaf8["task_create_if_not_running\n0x0000aaf8"]:::gen
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n0000b598["object_slot_add_table_0x48_0x4c_error_log_0x12\n0x0000b598"]:::gen
  n00009818["adj_get_7_if_31494_eq_5\n0x00009818"]:::gen
  n010307a0["adj_0x60_threshold_then_0103070c\n0x010307a0"]:::gen
  n01033e30["game_fn_01033e30\n0x01033e30"]:::named
  n0001ffd4["dmd_page_alloc\n0x0001ffd4"]:::named
  n00023c7c["bitmap_draw2\n0x00023c7c"]:::named
  n000215ac["text_draw_msg_page\n0x000215ac"]:::named
  n0000b248["task_running\n0x0000b248"]:::named
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n01022ae8["record_clear_mask_2111eac_set_2111ebc\n0x01022ae8"]:::gen
  n01022aa0["lit_battle_set_for_player\n0x01022aa0"]:::gen
  n01006760["six_mode_tests_or\n0x01006760"]:::gen
  n0103aff4["multiball_start_adding_balls\n0x0103aff4"]:::gen
  n010176e0["player_u16_2111e5c_set_10\n0x010176e0"]:::gen
  n0101e228["player_u16_2111e9c_set_0xb\n0x0101e228"]:::gen
  n01035d00["wizard_requirements_done_count\n0x01035d00"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n00004f78["error_log\n0x00004f78"]:::named
  n01036590["flag_0x3e_or_tasks_0xc5_running\n0x01036590"]:::gen
  n0103a5ec["balls_in_play\n0x0103a5ec"]:::named
  n0103aec0["multiball_start\n0x0103aec0"]:::named
  n0103628c["record_accessor_0c7ac4_x6\n0x0103628c"]:::gen
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n0103657c["game_flag_0x3e_test\n0x0103657c"]:::gen
  n0002fe30["strcpy\n0x0002fe30"]:::named
  n0002fe4c["strlen\n0x0002fe4c"]:::named
  n0104fb94["hex_digit_value\n0x0104fb94"]:::gen
  n0002d1b4["udiv32\n0x0002d1b4"]:::gen
  n0002fef0 --> n0002c75c
  n0002fef0 --> n0002c124
  n0002fef0 --> n0002d24c
  n01002f0c --> n01002ac8
  n01002f0c --> n01002b28
  n01002f0c --> n01023538
  n01002f0c --> n0001aa40
  n01002f0c --> n0001caf0
  n01002f0c --> n00007c10
  n01002f0c --> n00000c3c
  n01002f0c --> n0000af20
  n01002f0c --> n0000aa04
  n01006704 --> n01019058
  n01006704 --> n01027698
  n01006704 --> n0102970c
  n010067bc --> n01017780
  n010067bc --> n0101e2c8
  n010067bc --> n0101c8a4
  n01007b40 --> n000180c8
  n01007b40 --> n0000ab4c
  n01007b40 --> n00017650
  n0100a788 --> n00000c3c
  n0100a788 --> n010237ac
  n0100a788 --> n010365c4
  n0100a788 --> n01010174
  n0100a788 --> n0000b2ac
  n0100a788 --> n0000acfc
  n0100a788 --> n000251f4
  n0100a788 --> n00007c10
  n0100bd1c --> n0100bcc0
  n0100bd1c --> n0001aa40
  n0100dcc0 --> n0001aa40
  n0100ff58 --> n00005b58
  n0100ff80 --> n01006704
  n0100ff80 --> n01035db4
  n0100ff80 --> n0100ff58
  n0100ff80 --> n010067bc
  n0100fff0 --> n0100ff80
  n0100fff0 --> n01023538
  n0100fff0 --> n0001caf0
  n0100fff0 --> n00005a88
  n0100fff0 --> n0000ab4c
  n0100fff0 --> n0001aa40
  n0100fff0 --> n00000c3c
  n0100fff0 --> n01035af0
  n01010174 --> n0100ff6c
  n01010174 --> n0100feb4
  n01010174 --> n01023538
  n01010174 --> n0100fee8
  n01010174 --> n0001caf0
  n01010174 --> n00000c3c
  n01010174 --> n000209b4
  n01010330 --> n0000aaf8
  n010103c0 --> n0100ff6c
  n010103c0 --> n00005a38
  n010103c0 --> n01010330
  n010103c0 --> n00017650
  n010103f8 --> n0100ff6c
  n010103f8 --> n00005a38
  n010103f8 --> n01010330
  n01010544 --> n0000b598
  n01010544 --> n00007c10
  n01010544 --> n00009818
  n01010544 --> n010307a0
  n01010544 --> n01033e30
  n01010544 --> n000251f4
  n01010544 --> n0001ffd4
  n01010544 --> n00023c7c
  n01010544 --> n000215ac
  n01010958 --> n0100ff6c
  n01010958 --> n0000b248
  n01010958 --> n00020a90
  n01022b88 --> n01022ae8
  n01022b88 --> n0001aa40
  n01022b88 --> n01022aa0
  n01022b88 --> n00017650
  n01024a60 --> n01006760
  n01024a60 --> n00005b58
  n01024a60 --> n0103aff4
  n01024a60 --> n00005a88
  n01027510 --> n0001aa40
  n01029558 --> n0001aa40
  n010359f4 --> n0001aa40
  n010359f4 --> n01022b88
  n010359f4 --> n010176e0
  n010359f4 --> n0101e228
  n01035ad0 --> n010359f4
  n01035af0 --> n0001aa40
  n01035af0 --> n01035d00
  n01035af0 --> n00000340
  n01035af0 --> n00005b58
  n01035af0 --> n00005a88
  n01035af0 --> n01007b40
  n01035af0 --> n00000c3c
  n01035af0 --> n00004f78
  n01035d50 --> n0001aa40
  n01035db4 --> n01033e30
  n01035db4 --> n0001aa40
  n01036318 --> n01036590
  n010363b4 --> n01035d50
  n010363b4 --> n01006704
  n010363b4 --> n0100ff6c
  n010363ec --> n010363b4
  n010363ec --> n0103a5ec
  n010363ec --> n0103aec0
  n010363ec --> n01006704
  n010363ec --> n00005a38
  n010363ec --> n00005a88
  n010363ec --> n0001aa40
  n010363ec --> n01035ad0
  n010363ec --> n00000c3c
  n010363ec --> n01023538
  n010363ec --> n0001caf0
  n010365c4 --> n01036590
  n010365c4 --> n0103628c
  n010365c4 --> n01023538
  n010365c4 --> n0001caf0
  n010365c4 --> n000209b4
  n010365c4 --> n00000c3c
  n010367c4 --> n0000b248
  n010367c4 --> n0000ae1c
  n010367c4 --> n00005a88
  n010367c4 --> n00017650
  n01036814 --> n0000ab4c
  n0103686c --> n01036590
  n0103686c --> n00005a38
  n0103686c --> n0000ae1c
  n0103686c --> n01036814
  n01037018 --> n0103657c
  n01037018 --> n0000b248
  n01037018 --> n00020a90
  n0105233c --> n0002fe30
  n0105233c --> n0002fe4c
  n0105233c --> n0104fb94
  n0105233c --> n0002d1b4
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
