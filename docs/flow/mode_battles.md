# Mode diagram: battles

**Visual diagram: [mode_battles.svg](mode_battles.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 150 nodes (103 roots = functions containing the addresses cited by `rom/rules/modes/battles.md`), 349 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n00019e44["game_start_if_no_task_0x29_0x2a_event_0x1e\n0x00019e44"]:::root
  n0002fef0["vsprintf\n0x0002fef0"]:::root
  n01002f0c["combo_shot\n0x01002f0c"]:::root
  n010062f0["pause_timers\n0x010062f0"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n0100683c["timers_paused\n0x0100683c"]:::root
  n0100a788["mode_switch_case_2_status_0x310_audit_0x45_init_chain\n0x0100a788"]:::root
  n0100b058["player_byte_2111d53_get\n0x0100b058"]:::root
  n0100ff80["side_mode_gate\n0x0100ff80"]:::root
  n0100fff0["wizard_side_mode_start\n0x0100fff0"]:::root
  n01012178["first_table_040c67d0_mask_match\n0x01012178"]:::root
  n0101224c["timer_task_countdown_34f14_then_total_0xab\n0x0101224c"]:::root
  n01012318["start_mode_aa_ab_reset_state_0x34f04_adj_0x4f\n0x01012318"]:::root
  n0101245c["timer_add_seconds_cap_90_task_0xaa\n0x0101245c"]:::root
  n01012508["mode_award_score_add_by_mask_0x34f08\n0x01012508"]:::root
  n010127c8["end_mode_tasks_0xaa_0xab_if_010121f4\n0x010127c8"]:::root
  n010141a4["timer_task_0xa4_countdown_value_34f70_then_total\n0x010141a4"]:::root
  n010142dc["start_mode_a4_a5_task_0xa4_choice_by_player_dword_0x2111e34\n0x010142dc"]:::root
  n0101449c["mode_start_state_if_player_dword_2111e34_eq1\n0x0101449c"]:::root
  n0101456c["mode_a5_progress_counter_0x34f7c_cap_0xf\n0x0101456c"]:::root
  n01014638["mode_award_score_add_by_mask_0x34f6c\n0x01014638"]:::root
  n01014970["end_mode_tasks_0xa4_0xa5_if_01014108\n0x01014970"]:::root
  n01015dc0["start_mode_task_0xa2_adj_0x4b_score_100000\n0x01015dc0"]:::root
  n01015ee0["timer_add_seconds_cap_90_task_0xa2\n0x01015ee0"]:::root
  n01015f8c["mode_award_score_add_25000_by_mask_0x34fc0\n0x01015f8c"]:::root
  n010161e4["toggle_bit_313bc_inc_313b8_leff_0x78_score_10000\n0x010161e4"]:::root
  n0101633c["end_mode_tasks_0xa2_0xa3_if_01015c04\n0x0101633c"]:::root
  n01017824["mode_loop_wait_display_idle_0x138_task_sleep_0x5d_counter_0x35018\n0x01017824"]:::root
  n0101795c["timed_battle_start_tasks_0x9c_0x68\n0x0101795c"]:::root
  n01017a78["timed_battle_add_seconds_0x9c\n0x01017a78"]:::root
  n01017b24["mode_award_score_add_25000_by_mask_0x35010\n0x01017b24"]:::root
  n01017d40["start_task_0x80_arg_0003501c_unless_attract\n0x01017d40"]:::root
  n01017d98["end_mode_tasks_0x9c_0x9d_if_01017794\n0x01017d98"]:::root
  n01018884["gated_by_task_0x68_deff_0x5c_of_01017780\n0x01018884"]:::root
  n010190e0["value_200000_50000a_50000b_cap_500000\n0x010190e0"]:::root
  n01019150["multiball_start_balls_in_play_adj_0x4e_score_100000_flags_0x1e_0x1d\n0x01019150"]:::root
  n01019294["mode_award_score_add_by_mask_0x3505c\n0x01019294"]:::root
  n01019518["flag_0x1e_clear_kill_0xa8_0xa9_if_01019058\n0x01019518"]:::root
  n01019550["mudflap_skids_one_ball_end\n0x01019550"]:::root
  n01019594["kill_task_0xa9_set_flag_0x1e\n0x01019594"]:::root
  n0101ab5c["player_dword_2111e6c_clamp_table_040c6b3c\n0x0101ab5c"]:::root
  n0101ad90["value_200000_50000n_cap_500000_b\n0x0101ad90"]:::root
  n0101adc8["start_mode_a6_a7_load_player_dwords_0x2111e6c_0x2111e7c\n0x0101adc8"]:::root
  n0101af10["timer_add_seconds_cap_90_task_0xa6\n0x0101af10"]:::root
  n0101afbc["mode_award_score_add_25000_by_mask_0x350a8\n0x0101afbc"]:::root
  n0101b328["end_mode_tasks_0xa6_0xa7_if_0101aca4\n0x0101b328"]:::root
  n0101c910["pick_random_unset_bit_of_3_table_0x40c6c1c_mask_0x350f8\n0x0101c910"]:::root
  n0101ca6c["value_200000_50000n_cap_500000_a\n0x0101ca6c"]:::root
  n0101caa4["start_mode_task_0xa0_adj_0x4a_score_100000\n0x0101caa4"]:::root
  n0101cbc0["timer_add_seconds_cap_90_task_0xa0\n0x0101cbc0"]:::root
  n0101cc6c["mode_award_score_add_25000_by_mask_0x350f4\n0x0101cc6c"]:::root
  n0101ceb8["end_mode_tasks_0xa0_0xa1_if_0101c8b8\n0x0101ceb8"]:::root
  n0101e3c8["value_200000_25000n_cap_500000_a\n0x0101e3c8"]:::root
  n0101e400["start_mode_task_0x9e_adj_0x49_score_100000\n0x0101e400"]:::root
  n0101e528["timed_battle_add_seconds_0x9e\n0x0101e528"]:::root
  n0101e5d4["mode_award_score_add_25000_by_mask_0x35148\n0x0101e5d4"]:::root
  n0101e8ac["end_mode_tasks_0x9e_0x9f_if_0101e2dc\n0x0101e8ac"]:::root
  n0101fd34["value_10000_10000a_5000b_cap_75000_at_2111f23\n0x0101fd34"]:::root
  n0101fdac["clu_start_allowed_and_player_side_mask_0x2111ebc_nibbles\n0x0101fdac"]:::root
  n0101fe98["mode_start_reset\n0x0101fe98"]:::root
  n0101ffa0["pick_random_bit_from_player_dword_0x2111eec_table_0x40c6d40\n0x0101ffa0"]:::root
  n01020074["check_mode_record_score_x_0101fd34_deff_0x5b\n0x01020074"]:::root
  n01022854["lamp_refresh_from_table_0x040c6d00\n0x01022854"]:::root
  n010229ec["battle_next_choice\n0x010229ec"]:::root
  n01022aa0["lit_battle_set_for_player\n0x01022aa0"]:::root
  n01022b88["battles_end_by_mask\n0x01022b88"]:::root
  n01022c20["player_state_reset_2111f23_2111eac_2111ebc\n0x01022c20"]:::root
  n01022ca8["battle_move_lit_allowed\n0x01022ca8"]:::root
  n01022cf8["battle_lit_advance\n0x01022cf8"]:::root
  n01022d7c["player_dword_2111ecc_0x10_if_side1_else_1\n0x01022d7c"]:::root
  n01022dbc["player_dword_2111ecc_1_if_side1_else_0x10\n0x01022dbc"]:::root
  n01022e08["battle_start\n0x01022e08"]:::root
  n01022f34["call_01022e08\n0x01022f34"]:::root
  n01022f64["any_battle_running\n0x01022f64"]:::root
  n01023048["battles_call_01022fc4_for_running\n0x01023048"]:::root
  n01023058["record_check_audit_set_player_bits_2111ebc\n0x01023058"]:::root
  n010230d0["check_8_records_040c6e08_mask\n0x010230d0"]:::root
  n01023150["lamp_show_body_set_bits_banks_0x40c6e08\n0x01023150"]:::root
  n010232d4["mode_hooks_register_0x3515c_leff_rule_0x35174_events_0x26_0x65_0x1d\n0x010232d4"]:::root
  n01023538["shot_multiplier_get\n0x01023538"]:::root
  n01024b14["combine_timed_mode_progress_calls_0101cbc0_01015ee0_0101af10_0101245c\n0x01024b14"]:::root
  n010260d8["optimus_battle_gate\n0x010260d8"]:::root
  n0103096c["no_multiball_running\n0x0103096c"]:::root
  n01032f8c["switch_handler_by_byte_0x34_task_0x3f_0x40_0x41_task_0x53\n0x01032f8c"]:::root
  n01033244["award_audit_0x41_mode_level1_start_all_modes\n0x01033244"]:::root
  n010332e4["start_mode_level_by_FUN_0000febc_7_else_01033244\n0x010332e4"]:::root
  n01033354["ball_end_multi_mode_start_logic_febc_7_8\n0x01033354"]:::root
  n01033488["award_audit_0x42_mode_level5_start_all_modes\n0x01033488"]:::root
  n01033530["ball_end_step_by_FUN_0000febc_7_9_calls_01033488\n0x01033530"]:::root
  n01033824["award_audit_0x43_level2_3_start_all_modes_score_0x492\n0x01033824"]:::root
  n01033918["award_audit_0x44_level4_5_start_all_modes_score_0x492\n0x01033918"]:::root
  n01033adc["award_audit_0x47_score_0x1e\n0x01033adc"]:::root
  n01033f94["player_side_init\n0x01033f94"]:::root
  n01034198["deff_040_message_id_computed_at_run_time\n0x01034198"]:::root
  n010359ac["call_010359f4_for_1_and_2_return_1\n0x010359ac"]:::root
  n010359f4["per_player_loop_11_records_0x0211210c_init_mode_chain\n0x010359f4"]:::root
  n01035ad0["call_010359f4_for_1_and_2\n0x01035ad0"]:::root
  n01035af0["wizard_requirement_set\n0x01035af0"]:::root
  n01035db4["wizard_side_five_done\n0x01035db4"]:::root
  n01035ea8["wizard_requirement_lamps_update\n0x01035ea8"]:::root
  n010363b4["wizard_multiball_gate\n0x010363b4"]:::root
  n010363ec["wizard_mb_start\n0x010363ec"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n0000b248["task_running\n0x0000b248"]:::named
  n00006e50["event_post\n0x00006e50"]:::named
  n0000b4b0["task_set_id\n0x0000b4b0"]:::named
  n0000b534["task_get_flags\n0x0000b534"]:::gen
  n0000b56c["task_set_flags\n0x0000b56c"]:::gen
  n00006668["call_000065c4_for_each_0_to_3145c\n0x00006668"]:::gen
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n0001aa40["current_player\n0x0001aa40"]:::named
  n0001cb0c["score_add_player\n0x0001cb0c"]:::named
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n0001abb4["next_up\n0x0001abb4"]:::named
  n00019d30["starts_deff_0x1a_0x13_leff_0x10\n0x00019d30"]:::named
  n0002c75c["sdivmod64_a\n0x0002c75c"]:::gen
  n0002c124["sdivmod64_b\n0x0002c124"]:::gen
  n0002d24c["udivmod64\n0x0002d24c"]:::gen
  n01002ac8["table_c5c7c_record\n0x01002ac8"]:::gen
  n01002b28["tasks_0x92_to_0x93_running\n0x01002b28"]:::gen
  n0001caf0["score_add\n0x0001caf0"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n0000aa04["task_create\n0x0000aa04"]:::named
  n01019058["game_flag_0x1e_test\n0x01019058"]:::gen
  n01027698["game_flag_0x1f_test\n0x01027698"]:::gen
  n0102970c["game_flag_0x22_test\n0x0102970c"]:::gen
  n0000d8ac["wrapper_call_10008_arg_0x314d8\n0x0000d8ac"]:::gen
  n01006634["tasks_0x5d_to_0x7e_running\n0x01006634"]:::gen
  n010237ac["deff_0x32_for_award_record\n0x010237ac"]:::gen
  n010365c4["wizard_mb_hit\n0x010365c4"]:::gen
  n01010174["wizard_side_mode_hit\n0x01010174"]:::gen
  n000251f4["snd_play\n0x000251f4"]:::named
  n0100ff58["game_flag_0x3d_test\n0x0100ff58"]:::gen
  n010067bc["any_timed_mode_running\n0x010067bc"]:::named
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n01006878["wait_display_idle\n0x01006878"]:::named
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n010122e0["value_100000_50000n_cap_500000\n0x010122e0"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n010121f4["tasks_0xaa_to_0xab_running\n0x010121f4"]:::gen
  n01012144["record_accessor_0c67d0_x6\n0x01012144"]:::gen
  n00025924["snd_call_sample_count\n0x00025924"]:::named
  n01012770["start_task_0x87_arg_00034f18_unless_attract\n0x01012770"]:::gen
  n00019e44 --> n0000b248
  n00019e44 --> n00006e50
  n00019e44 --> n0000b4b0
  n00019e44 --> n0000b534
  n00019e44 --> n0000b56c
  n00019e44 --> n00006668
  n00019e44 --> n00000c3c
  n00019e44 --> n0000acfc
  n00019e44 --> n0000ae1c
  n00019e44 --> n000209b4
  n00019e44 --> n0001aa40
  n00019e44 --> n0001cb0c
  n00019e44 --> n0000b2ac
  n00019e44 --> n0001abb4
  n00019e44 --> n00019d30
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
  n010062f0 --> n0000b248
  n010062f0 --> n0000aa04
  n01006704 --> n01019058
  n01006704 --> n01027698
  n01006704 --> n0102970c
  n0100683c --> n0000d8ac
  n0100683c --> n01006634
  n0100683c --> n0000b248
  n0100a788 --> n00000c3c
  n0100a788 --> n010237ac
  n0100a788 --> n010365c4
  n0100a788 --> n01010174
  n0100a788 --> n0000b2ac
  n0100a788 --> n0000acfc
  n0100a788 --> n000251f4
  n0100a788 --> n00007c10
  n0100b058 --> n0001aa40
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
  n0101224c --> n01006878
  n0101224c --> n0000acfc
  n0101224c --> n0100683c
  n0101224c --> n00020a90
  n0101224c --> n0000b4b0
  n0101224c --> n00017650
  n01012318 --> n0000b2ac
  n01012318 --> n0000af20
  n01012318 --> n0001aa40
  n01012318 --> n01012178
  n01012318 --> n010122e0
  n01012318 --> n00000340
  n01012318 --> n0001caf0
  n01012318 --> n0000ab4c
  n01012318 --> n0000aa04
  n01012318 --> n00005a38
  n0101245c --> n010121f4
  n0101245c --> n0000ae1c
  n0101245c --> n0000ab4c
  n0101245c --> n00017650
  n01012508 --> n010121f4
  n01012508 --> n01012144
  n01012508 --> n01023538
  n01012508 --> n0001caf0
  n01012508 --> n0001aa40
  n01012508 --> n000209b4
  n01012508 --> n00025924
  n010127c8 --> n010121f4
  n010127c8 --> n0000af20
  n010127c8 --> n01012770
  n010141a4 --> n0000b248
  n010141a4 --> n0000acfc
  n010141a4 --> n01006878
  n010141a4 --> n0100683c
  n010141a4 --> n0000b4b0
  n010141a4 --> n00017650
  n010142dc --> n0000b2ac
  n010142dc --> n0000af20
  n010142dc --> n0001aa40
  n010142dc --> n0000ab4c
  n010142dc --> n0000aa04
  n010142dc --> n00000340
  n010142dc --> n0001caf0
  n010142dc --> n00005a38
  n0101449c --> n0001aa40
  n0101449c --> n0000ae1c
  n0101449c --> n0000ab4c
  n0101456c --> n0001aa40
  n0101456c --> n0000ae1c
  n0101456c --> n0000ab4c
  n0101456c --> n00017650
  n01014638 --> n01023538
  n01014638 --> n0001caf0
  n01014638 --> n0001aa40
  n01014638 --> n000209b4
  n01014638 --> n00025924
  n01014638 --> n0000af20
  n01014970 --> n0000af20
  n01015dc0 --> n0000b2ac
  n01015dc0 --> n0000af20
  n01015dc0 --> n0001aa40
  n01015dc0 --> n00000340
  n01015dc0 --> n0001caf0
  n01015dc0 --> n0000ab4c
  n01015dc0 --> n0000aa04
  n01015dc0 --> n00005a38
  n01015ee0 --> n0000ae1c
  n01015ee0 --> n0000ab4c
  n01015ee0 --> n00017650
  n01015f8c --> n01023538
  n01015f8c --> n0001caf0
  n01015f8c --> n0001aa40
  n01015f8c --> n000209b4
  n01015f8c --> n00025924
  n01015f8c --> n00000340
  n01015f8c --> n0000ae1c
  n010161e4 --> n00007c10
  n010161e4 --> n0001caf0
  n0101633c --> n0000af20
  n01017824 --> n01006878
  n01017824 --> n0000acfc
  n01017824 --> n0100683c
  n01017824 --> n00020a90
  n01017824 --> n0001aa40
  n01017824 --> n0000b4b0
  n0101795c --> n0000b2ac
  n0101795c --> n0000af20
  n0101795c --> n0001aa40
  n0101795c --> n00000340
  n0101795c --> n0001caf0
  n0101795c --> n0000ab4c
  n0101795c --> n0000aa04
  n0101795c --> n00005a38
  n01017a78 --> n0000ae1c
  n01017a78 --> n0000ab4c
  n01017a78 --> n00017650
  n01017b24 --> n01023538
  n01017b24 --> n0001caf0
  n01017b24 --> n0001aa40
  n01017b24 --> n000209b4
  n01017b24 --> n00025924
  n01017d98 --> n0000af20
  n01017d98 --> n01017d40
  n01018884 --> n0000b248
  n01018884 --> n00020a90
  n010190e0 --> n0001aa40
  n01019150 --> n00000340
  n01019150 --> n0001caf0
  n01019150 --> n00005a88
  n01019150 --> n00005a38
  n01019150 --> n01006704
  n01019150 --> n0000ab4c
  n01019150 --> n0001aa40
  n01019294 --> n01023538
  n01019294 --> n0001caf0
  n01019294 --> n0001aa40
  n01019294 --> n000209b4
  n01019294 --> n00025924
  n01019294 --> n00005a88
  n01019518 --> n01019058
  n01019518 --> n00005a38
  n01019518 --> n0000af20
  n01019550 --> n01019058
  n01019550 --> n00005a38
  n01019550 --> n0000ab4c
  n01019550 --> n00017650
  n01019594 --> n0000b248
  n01019594 --> n0000ae1c
  n01019594 --> n00005a88
  n0101ab5c --> n0001aa40
  n0101adc8 --> n0000b2ac
  n0101adc8 --> n0000af20
  n0101adc8 --> n0001aa40
  n0101adc8 --> n0101ad90
  n0101adc8 --> n00000340
  n0101adc8 --> n0001caf0
  n0101adc8 --> n0000ab4c
  n0101adc8 --> n0000aa04
  n0101adc8 --> n00005a38
  n0101af10 --> n0000ae1c
  n0101af10 --> n0000ab4c
  n0101af10 --> n00017650
  n0101afbc --> n01023538
  n0101afbc --> n0001caf0
  n0101afbc --> n0001aa40
  n0101afbc --> n000209b4
  n0101afbc --> n00025924
  n0101afbc --> n0000af20
  n0101afbc --> n00000340
  n0101b328 --> n0000af20
  n0101caa4 --> n0000b2ac
  n0101caa4 --> n0000af20
  n0101caa4 --> n0101c910
  n0101caa4 --> n0001aa40
  n0101caa4 --> n0101ca6c
  n0101caa4 --> n00000340
  n0101caa4 --> n0001caf0
  n0101caa4 --> n0000ab4c
  n0101caa4 --> n0000aa04
  n0101caa4 --> n00005a38
  n0101cbc0 --> n0000ae1c
  n0101cbc0 --> n0000ab4c
  n0101cbc0 --> n00017650
  n0101cc6c --> n01023538
  n0101cc6c --> n0001caf0
  n0101cc6c --> n0001aa40
  n0101cc6c --> n000209b4
  n0101cc6c --> n00025924
  n0101ceb8 --> n0000af20
  n0101e400 --> n0000b2ac
  n0101e400 --> n0000af20
  n0101e400 --> n0001aa40
  n0101e400 --> n0101e3c8
  n0101e400 --> n00000340
  n0101e400 --> n0001caf0
  n0101e400 --> n0000ab4c
  n0101e400 --> n0000aa04
  n0101e400 --> n00005a38
  n0101e528 --> n0000ae1c
  n0101e528 --> n0000ab4c
  n0101e528 --> n00017650
  n0101e5d4 --> n01023538
  n0101e5d4 --> n0001caf0
  n0101e5d4 --> n0001aa40
  n0101e5d4 --> n000209b4
  n0101e5d4 --> n00025924
  n0101e8ac --> n0000af20
  n0101fd34 --> n0001aa40
  n0101fdac --> n01022ca8
  n0101fdac --> n0001aa40
  n0101fdac --> n0100ff58
  n0101fe98 --> n0001aa40
  n0101ffa0 --> n0001aa40
  n01020074 --> n0101fdac
  n01020074 --> n01023538
  n01020074 --> n0001aa40
  n01020074 --> n0001caf0
  n01020074 --> n000209b4
  n01020074 --> n00007c10
  n01022854 --> n0001aa40
  n01022854 --> n0101fdac
  n010229ec --> n0001aa40
  n01022aa0 --> n0001aa40
  n01022b88 --> n0001aa40
  n01022b88 --> n01022aa0
  n01022b88 --> n00017650
  n01022c20 --> n0101fe98
  n01022c20 --> n0001aa40
  n01022c20 --> n01022aa0
  n01022ca8 --> n01006704
  n01022ca8 --> n01022f64
  n01022ca8 --> n0100ff80
  n01022ca8 --> n010363b4
  n01022cf8 --> n01022ca8
  n01022cf8 --> n0001aa40
  n01022cf8 --> n010229ec
  n01022cf8 --> n00017650
  n01022d7c --> n0001aa40
  n01022dbc --> n0001aa40
  n01022e08 --> n0001aa40
  n01022e08 --> n0101fe98
  n01022e08 --> n00000c3c
  n01022e08 --> n01035af0
  n01022e08 --> n010229ec
  n01022f34 --> n01022e08
  n01023048 --> n00017650
  n01023058 --> n00000c3c
  n01023058 --> n0001aa40
  n010230d0 --> n01023058
  n010230d0 --> n00017650
  n01023150 --> n0000acfc
  n01023150 --> n0001aa40
  n01023538 --> n0000b248
  n01023538 --> n0001aa40
  n01024b14 --> n010067bc
  n01024b14 --> n01017a78
  n01024b14 --> n0101e528
  n01024b14 --> n00005a88
  n010260d8 --> n01027698
  n010260d8 --> n0102970c
  n0103096c --> n01006704
  n01032f8c --> n0000b248
  n01032f8c --> n010062f0
  n01032f8c --> n00006e50
  n01032f8c --> n00000c3c
  n01033244 --> n00000c3c
  n01033244 --> n010237ac
  n01033244 --> n010365c4
  n01033244 --> n01010174
  n010332e4 --> n01033244
  n01033354 --> n01033244
  n01033354 --> n01006704
  n01033488 --> n00000c3c
  n01033488 --> n010237ac
  n01033488 --> n010365c4
  n01033488 --> n01010174
  n01033530 --> n0000b248
  n01033530 --> n0000ae1c
  n01033824 --> n00000c3c
  n01033824 --> n010237ac
  n01033824 --> n010365c4
  n01033824 --> n01010174
  n01033918 --> n00000c3c
  n01033918 --> n010237ac
  n01033918 --> n010365c4
  n01033918 --> n01010174
  n01033adc --> n00000c3c
  n01033adc --> n01022cf8
  n01033f94 --> n00000340
  n01033f94 --> n0001aa40
  n01034198 --> n0001aa40
  n01034198 --> n000251f4
  n01034198 --> n0000acfc
  n010359ac --> n010359f4
  n010359f4 --> n0001aa40
  n010359f4 --> n01022b88
  n01035ad0 --> n010359f4
  n01035af0 --> n0001aa40
  n01035af0 --> n00000340
  n01035af0 --> n00005a88
  n01035af0 --> n00000c3c
  n01035db4 --> n0001aa40
  n01035ea8 --> n0001aa40
  n010363b4 --> n01006704
  n010363ec --> n010363b4
  n010363ec --> n01006704
  n010363ec --> n00005a38
  n010363ec --> n00005a88
  n010363ec --> n0001aa40
  n010363ec --> n01035ad0
  n010363ec --> n00000c3c
  n010363ec --> n01023538
  n010363ec --> n0001caf0
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
