# Mode diagram: combos_and_multipliers

**Visual diagram: [mode_combos_and_multipliers.svg](mode_combos_and_multipliers.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 142 nodes (51 roots = functions containing the addresses cited by `rom/rules/modes/combos_and_multipliers.md`), 205 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n01000d58["player_init_flags_0x4a_0x4b_dword_2111ce0_0x1e848\n0x01000d58"]:::root
  n01000dfc["player_u16_34b3c_add\n0x01000dfc"]:::root
  n01000e44["bonus_multiplier_add\n0x01000e44"]:::root
  n01000f38["bonus_total\n0x01000f38"]:::root
  n01000f68["player_dword_2111ce0_from_01000f00_if_flag_0x4b\n0x01000f68"]:::root
  n01000ffc["bonus_display_deff\n0x01000ffc"]:::root
  n010026ec["init_players_1_4_u16_2111d08_dword_2111d10_0x10001\n0x010026ec"]:::root
  n01002918["combo_best_update\n0x01002918"]:::root
  n01002afc["no_multiball_running\n0x01002afc"]:::root
  n01002b5c["combo_window_task\n0x01002b5c"]:::root
  n01002be4["combo_window_start\n0x01002be4"]:::root
  n01002c7c["combo_value\n0x01002c7c"]:::root
  n01002ca4["value_250000_50000n_cap_500000_34b90\n0x01002ca4"]:::root
  n01002d54["select_best_matching_entry_table_0x40c5cc0_stride_0x10\n0x01002d54"]:::root
  n01002f0c["combo_shot\n0x01002f0c"]:::root
  n01003104["lamp_show_set_clear_bit_list_table_0x40c5c7c\n0x01003104"]:::root
  n01003354["deff_048_message_id_computed_at_run_time_02lu_message_id_co\n0x01003354"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n0100a788["mode_switch_case_2_status_0x310_audit_0x45_init_chain\n0x0100a788"]:::root
  n0101795c["timed_battle_start_tasks_0x9c_0x68\n0x0101795c"]:::root
  n01020074["check_mode_record_score_x_0101fd34_deff_0x5b\n0x01020074"]:::root
  n01023048["battles_call_01022fc4_for_running\n0x01023048"]:::root
  n01023418["award_records_reset_for_player\n0x01023418"]:::root
  n01023538["shot_multiplier_get\n0x01023538"]:::root
  n01023650["blink_counter_351c4_ramp_6_to_2_and_back\n0x01023650"]:::root
  n010236e8["shot_multipliers_light\n0x010236e8"]:::root
  n010237ac["deff_0x32_for_award_record\n0x010237ac"]:::root
  n01023a84["lamps_by_table_040c6f58_player_byte_vs_limit\n0x01023a84"]:::root
  n01023b10["deff_049_body_leff_0x24\n0x01023b10"]:::root
  n01023c5c["deff_050_body_leff_0x26_snd_0x5b_0x5c_0x5d\n0x01023c5c"]:::root
  n01024924["start_task_0x5f_return_1\n0x01024924"]:::root
  n0102dad8["clear_player_u16_02112080\n0x0102dad8"]:::root
  n0102db28["lanes_left_hit\n0x0102db28"]:::root
  n0102dd58["kill_0x61_0x63_lamp_layer_0x4c_unless_attract\n0x0102dd58"]:::root
  n0102e208["lanes_right_hit\n0x0102e208"]:::root
  n0102f1c0["set_word_021120ac_clear_021120a8\n0x0102f1c0"]:::root
  n0102f1f0["set_word_021120ae\n0x0102f1f0"]:::root
  n0102f200["per_player_text_draw_status_attract_or_current_player\n0x0102f200"]:::root
  n01032d2c["score_add_unless_attract\n0x01032d2c"]:::root
  n01032d5c["switch_handler_entry_find_8_status_0x310_0103196c\n0x01032d5c"]:::root
  n01032dac["switch_handler_exit_status_0x310_0x311_kill_tasks_100_0x66\n0x01032dac"]:::root
  n010332e4["start_mode_level_by_FUN_0000febc_7_else_01033244\n0x010332e4"]:::root
  n01033488["award_audit_0x42_mode_level5_start_all_modes\n0x01033488"]:::root
  n01033530["ball_end_step_by_FUN_0000febc_7_9_calls_01033488\n0x01033530"]:::root
  n010335d0["award_pause_0x9c_score_0xa00_leff_0x33\n0x010335d0"]:::root
  n0103361c["award_pause_0x9c_score_0xa00_leff_0x34\n0x0103361c"]:::root
  n01033824["award_audit_0x43_level2_3_start_all_modes_score_0x492\n0x01033824"]:::root
  n01033918["award_audit_0x44_level4_5_start_all_modes_score_0x492\n0x01033918"]:::root
  n01033b3c["start_modes_level3_all_unless_task_0x54\n0x01033b3c"]:::root
  n0103a4f0["task_slot_idle\n0x0103a4f0"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n0001aa40["current_player\n0x0001aa40"]:::named
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n01000f00["sum_01000eac_01000ee0\n0x01000f00"]:::gen
  n01000f18["bonus_multiplier_get\n0x01000f18"]:::gen
  n0000b598["object_slot_add_table_0x48_0x4c_error_log_0x12\n0x0000b598"]:::gen
  n01033e30["game_fn_01033e30\n0x01033e30"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n0001ffd4["dmd_page_alloc\n0x0001ffd4"]:::named
  n0001fb78["dmd_clear_bg_page\n0x0001fb78"]:::gen
  n00023c7c["bitmap_draw2\n0x00023c7c"]:::named
  n000215ac["text_draw_msg_page\n0x000215ac"]:::named
  n010302ec["deff_status_frames\n0x010302ec"]:::named
  n000200a0["dmd_page_alloc_pair\n0x000200a0"]:::named
  n000217b4["text_printf_msg_fit_page\n0x000217b4"]:::named
  n00021660["text_printf_msg\n0x00021660"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n0002174c["text_draw_msg_fit\n0x0002174c"]:::named
  n0001a928["player_number_checked\n0x0001a928"]:::gen
  n01002b40["not_FUN_0103a4f0_3\n0x01002b40"]:::gen
  n0000b4b0["task_set_id\n0x0000b4b0"]:::named
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n01002b28["tasks_0x92_to_0x93_running\n0x01002b28"]:::gen
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n0000aa04["task_create\n0x0000aa04"]:::named
  n0002d1b4["udiv32\n0x0002d1b4"]:::gen
  n0002d71c["unsigned_divide_shift_subtract\n0x0002d71c"]:::gen
  n01002ac8["table_c5c7c_record\n0x01002ac8"]:::gen
  n0001caf0["score_add\n0x0001caf0"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n00007f1c["current_task_call_7f60_if_flag_0x20\n0x00007f1c"]:::gen
  n00007200["lamp_layer_alloc\n0x00007200"]:::gen
  n000076d0["lamp_bit_clear\n0x000076d0"]:::gen
  n010307a0["adj_0x60_threshold_then_0103070c\n0x010307a0"]:::gen
  n0000ba94["random_below\n0x0000ba94"]:::named
  n00023e58["palette_identity\n0x00023e58"]:::named
  n00023e70["byte_array_fill_range_clamped_0xf\n0x00023e70"]:::gen
  n0001fd04["dmd_fill_fg_page\n0x0001fd04"]:::gen
  n01019058["game_flag_0x1e_test\n0x01019058"]:::gen
  n01027698["game_flag_0x1f_test\n0x01027698"]:::gen
  n0102970c["game_flag_0x22_test\n0x0102970c"]:::gen
  n010365c4["wizard_mb_hit\n0x010365c4"]:::gen
  n01010174["wizard_side_mode_hit\n0x01010174"]:::gen
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n010177ec["word_35010_from_table_040c6a40_index_313c0\n0x010177ec"]:::gen
  n01017924["value_100000_12500n_cap_500000\n0x01017924"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n0101fdac["clu_start_allowed_and_player_side_mask_0x2111ebc_nibbles\n0x0101fdac"]:::gen
  n0101fcb4["record_accessor_0c6d00_x5\n0x0101fcb4"]:::gen
  n000209b4["deff_start\n0x000209b4"]:::named
  n01022fc4["record_check_returns_mask\n0x01022fc4"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n00004f78["error_log\n0x00004f78"]:::named
  n01023494["shot_multipliers_lightable\n0x01023494"]:::gen
  n0000aaf8["task_create_if_not_running\n0x0000aaf8"]:::gen
  n010235d0["player_counter_add_clamped_table_040c6f5c\n0x010235d0"]:::gen
  n00007714["lamp_clear_bit_banks_and_blink\n0x00007714"]:::gen
  n00007858["bitmask_set_two_bits_by_index_7578\n0x00007858"]:::gen
  n0001fbb0["dmd_clear_both_pages\n0x0001fbb0"]:::gen
  n00020220["deff_frame_sleep\n0x00020220"]:::named
  n0001fce0["dmd_fill_bg_page\n0x0001fce0"]:::gen
  n00023d28["bitmap_draw\n0x00023d28"]:::named
  n0103058c["dmd_page_loop\n0x0103058c"]:::gen
  n01007b40["start_task_0x5f_when_000180c8\n0x01007b40"]:::gen
  n000079ac["bitmask_test_two_bits_by_index_7578\n0x000079ac"]:::gen
  n000077a0["lamp_set_bit_banks\n0x000077a0"]:::gen
  n000088d4["check_bit_list_entry_table_40d1510\n0x000088d4"]:::gen
  n0000b7e4["effect_tasks_kill_by_id\n0x0000b7e4"]:::gen
  n00008ce0["apply_bit_list_entry_table_40d1510_error_log_0x30\n0x00008ce0"]:::gen
  n0001a94c["num_players\n0x0001a94c"]:::named
  n0102f190["get_dword_021120b4\n0x0102f190"]:::gen
  n0001cacc["player_word_021109e4\n0x0001cacc"]:::gen
  n0000d8ac["wrapper_call_10008_arg_0x314d8\n0x0000d8ac"]:::gen
  n000068ec["find_entry_table_31458_by_id_stride_0x40\n0x000068ec"]:::gen
  n0000d464["switch_bit_test_36902\n0x0000d464"]:::gen
  n0103196c["side_choice_cursor_shift_down\n0x0103196c"]:::gen
  n010319b0["side_choice_cursor_shift_up\n0x010319b0"]:::gen
  n0000febc["table_040cfd20_get_first_word\n0x0000febc"]:::gen
  n0000ff00["table_040cfd20_set_4_words\n0x0000ff00"]:::gen
  n01033244["award_audit_0x41_mode_level1_start_all_modes\n0x01033244"]:::gen
  n0102bc48["vcall_0x14_after_0102bc28\n0x0102bc48"]:::named
  n01033f54["side_choice_finish_deff_0x29\n0x01033f54"]:::gen
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n010062f0["pause_timers\n0x010062f0"]:::gen
  n01031630["skill_shot_top_lane_hit\n0x01031630"]:::gen
  n010047b8["fast_scoring_switch_hook\n0x010047b8"]:::gen
  n0002fe30["strcpy\n0x0002fe30"]:::named
  n0002fe4c["strlen\n0x0002fe4c"]:::named
  n0104fb94["hex_digit_value\n0x0104fb94"]:::gen
  n01000d58 --> n00005b58
  n01000d58 --> n0001aa40
  n01000d58 --> n00005a38
  n01000dfc --> n0001aa40
  n01000e44 --> n0001aa40
  n01000f38 --> n01000f00
  n01000f38 --> n01000f18
  n01000f68 --> n00005b58
  n01000f68 --> n01000f00
  n01000f68 --> n0001aa40
  n01000ffc --> n0000b598
  n01000ffc --> n01000f00
  n01000ffc --> n01033e30
  n01000ffc --> n000251f4
  n01000ffc --> n0001ffd4
  n01000ffc --> n0001fb78
  n01000ffc --> n00023c7c
  n01000ffc --> n000215ac
  n01000ffc --> n010302ec
  n01000ffc --> n000200a0
  n01000ffc --> n000217b4
  n01000ffc --> n00021660
  n01000ffc --> n0000acfc
  n01000ffc --> n0002174c
  n010026ec --> n0001a928
  n01002918 --> n0001aa40
  n01002afc --> n01006704
  n01002b5c --> n0000acfc
  n01002b5c --> n01002b40
  n01002b5c --> n0000b4b0
  n01002b5c --> n00017650
  n01002be4 --> n01002b28
  n01002be4 --> n0000af20
  n01002be4 --> n01002afc
  n01002be4 --> n0000aa04
  n01002be4 --> n00017650
  n01002d54 --> n0002d1b4
  n01002d54 --> n0002d71c
  n01002f0c --> n01002ac8
  n01002f0c --> n01002b28
  n01002f0c --> n01023538
  n01002f0c --> n0001aa40
  n01002f0c --> n0001caf0
  n01002f0c --> n00007c10
  n01002f0c --> n00000c3c
  n01002f0c --> n0000af20
  n01002f0c --> n0000aa04
  n01003104 --> n00007f1c
  n01003104 --> n00007200
  n01003104 --> n000076d0
  n01003104 --> n0000acfc
  n01003354 --> n010307a0
  n01003354 --> n000251f4
  n01003354 --> n0000ba94
  n01003354 --> n00023e58
  n01003354 --> n00023e70
  n01003354 --> n0001fd04
  n01003354 --> n000217b4
  n01003354 --> n00021660
  n01003354 --> n000200a0
  n01003354 --> n000215ac
  n01006704 --> n01019058
  n01006704 --> n01027698
  n01006704 --> n0102970c
  n0100a788 --> n00000c3c
  n0100a788 --> n010237ac
  n0100a788 --> n010365c4
  n0100a788 --> n01010174
  n0100a788 --> n0000b2ac
  n0100a788 --> n0000acfc
  n0100a788 --> n000251f4
  n0100a788 --> n00007c10
  n0101795c --> n0000b2ac
  n0101795c --> n0000af20
  n0101795c --> n010177ec
  n0101795c --> n0001aa40
  n0101795c --> n01017924
  n0101795c --> n00000340
  n0101795c --> n0001caf0
  n0101795c --> n0000ab4c
  n0101795c --> n0000aa04
  n0101795c --> n00005a38
  n01020074 --> n0101fdac
  n01020074 --> n0101fcb4
  n01020074 --> n01023538
  n01020074 --> n0001aa40
  n01020074 --> n0001caf0
  n01020074 --> n000209b4
  n01020074 --> n00007c10
  n01023048 --> n01022fc4
  n01023048 --> n00017650
  n01023418 --> n00005b58
  n01023418 --> n0001aa40
  n01023418 --> n00005a38
  n01023538 --> n0000b248
  n01023538 --> n0001aa40
  n01023538 --> n00004f78
  n01023650 --> n0000acfc
  n01023650 --> n00017650
  n010236e8 --> n01023494
  n010236e8 --> n0001aa40
  n010236e8 --> n0000b248
  n010236e8 --> n0000aaf8
  n010236e8 --> n00017650
  n010237ac --> n0001aa40
  n010237ac --> n010235d0
  n010237ac --> n000209b4
  n010237ac --> n00004f78
  n010237ac --> n00017650
  n01023a84 --> n0001aa40
  n01023a84 --> n00007714
  n01023a84 --> n00007858
  n01023b10 --> n0000b598
  n01023b10 --> n00007c10
  n01023b10 --> n0001fbb0
  n01023b10 --> n0102f200
  n01023b10 --> n00021660
  n01023b10 --> n000217b4
  n01023b10 --> n00020220
  n01023c5c --> n00023e58
  n01023c5c --> n000251f4
  n01023c5c --> n0000b598
  n01023c5c --> n00007c10
  n01023c5c --> n0001ffd4
  n01023c5c --> n0001fce0
  n01023c5c --> n00023d28
  n01023c5c --> n000215ac
  n01023c5c --> n00021660
  n01023c5c --> n010302ec
  n01023c5c --> n0103058c
  n01024924 --> n01007b40
  n0102dad8 --> n0001aa40
  n0102db28 --> n000079ac
  n0102db28 --> n000077a0
  n0102db28 --> n000088d4
  n0102db28 --> n00007c10
  n0102db28 --> n000251f4
  n0102db28 --> n0001caf0
  n0102db28 --> n0001aa40
  n0102db28 --> n01033e30
  n0102db28 --> n000209b4
  n0102dd58 --> n0000b7e4
  n0102dd58 --> n00008ce0
  n0102e208 --> n000079ac
  n0102e208 --> n000077a0
  n0102e208 --> n000088d4
  n0102e208 --> n00007c10
  n0102e208 --> n000251f4
  n0102e208 --> n0001caf0
  n0102e208 --> n0001aa40
  n0102e208 --> n01033e30
  n0102e208 --> n000209b4
  n0102f200 --> n0001aa40
  n0102f200 --> n0001a94c
  n0102f200 --> n00023e58
  n0102f200 --> n0102f190
  n0102f200 --> n00021660
  n0102f200 --> n0001cacc
  n0102f200 --> n0000d8ac
  n01032d2c --> n01000dfc
  n01032d2c --> n0001caf0
  n01032d5c --> n000068ec
  n01032d5c --> n0000d464
  n01032d5c --> n0103196c
  n01032d5c --> n00004f78
  n01032dac --> n000068ec
  n01032dac --> n0000d464
  n01032dac --> n010319b0
  n010332e4 --> n0000febc
  n010332e4 --> n0000ff00
  n010332e4 --> n01033244
  n010332e4 --> n0102bc48
  n01033488 --> n00000c3c
  n01033488 --> n010237ac
  n01033488 --> n010365c4
  n01033488 --> n01010174
  n01033530 --> n01033f54
  n01033530 --> n0000febc
  n01033530 --> n0000b248
  n01033530 --> n0000ae1c
  n01033530 --> n0000ff00
  n010335d0 --> n010062f0
  n010335d0 --> n01031630
  n010335d0 --> n010047b8
  n0103361c --> n010062f0
  n0103361c --> n01031630
  n0103361c --> n010047b8
  n01033824 --> n00000c3c
  n01033824 --> n010237ac
  n01033824 --> n010365c4
  n01033824 --> n01010174
  n01033918 --> n00000c3c
  n01033918 --> n010237ac
  n01033918 --> n010365c4
  n01033918 --> n01010174
  n01033b3c --> n0000b248
  n01033b3c --> n010237ac
  n01033b3c --> n010365c4
  n01033b3c --> n01010174
  n0103a4f0 --> n0000b248
  n0103a4f0 --> n00004f78
  n0105233c --> n0002fe30
  n0105233c --> n0002fe4c
  n0105233c --> n0104fb94
  n0105233c --> n0002d1b4
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
