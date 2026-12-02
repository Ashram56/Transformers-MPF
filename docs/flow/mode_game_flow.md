# Mode diagram: game_flow

**Visual diagram: [mode_game_flow.svg](mode_game_flow.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 150 nodes (78 roots = functions containing the addresses cited by `rom/rules/modes/game_flow.md`), 237 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n0000e264["event_hooks_0x368d0_0x368d4_register_or_clear\n0x0000e264"]:::root
  n00017a28["fn_leff_0xe\n0x00017a28"]:::root
  n00017acc["ball_save_arm\n0x00017acc"]:::root
  n00017b3c["starts_deff_0x14_leff_0xf_audit_0x2b\n0x00017b3c"]:::root
  n00018090["player_counts_37598_3759b_nonzero\n0x00018090"]:::root
  n000180c8["stat_counter_increment\n0x000180c8"]:::root
  n00018170["extra_ball_award_counter_0x31614_or_score_add\n0x00018170"]:::root
  n00018204["extra_ball_consume_0x37598_0x3759b_then_award\n0x00018204"]:::root
  n00018d54["starts_deff_0x1f_0x20\n0x00018d54"]:::root
  n00019668["match_run\n0x00019668"]:::root
  n00019c64["game_init\n0x00019c64"]:::root
  n00019d30["starts_deff_0x1a_0x13_leff_0x10\n0x00019d30"]:::root
  n00019e44["game_start_if_no_task_0x29_0x2a_event_0x1e\n0x00019e44"]:::root
  n0001a144["game_end_sequence_event_0x2a_0x2b_high_score_entry_attract_start\n0x0001a144"]:::root
  n0001a94c["num_players\n0x0001a94c"]:::root
  n0001aa40["current_player\n0x0001aa40"]:::root
  n0001abb4["next_up\n0x0001abb4"]:::root
  n0001cce0["set_player_index_checked\n0x0001cce0"]:::root
  n0001d534["tilt_or_game_abort_event_0x55_0x54_status_0x200\n0x0001d534"]:::root
  n0001d7a0["special_award_adj_0x17_switch_or_score_add\n0x0001d7a0"]:::root
  n0001da38["extra_allowed_status_0x200_clear_adj_0x40\n0x0001da38"]:::root
  n0001da8c["award_event_0x68_0x69_deff_leff_snd_limit_adj_0x20\n0x0001da8c"]:::root
  n0001db40["fn_audit_0x2a\n0x0001db40"]:::root
  n0001dc14["task_2e\n0x0001dc14"]:::root
  n0001e328["tournament_compare_player_scores_event_0x33_0x34_0x35_deff_0x23\n0x0001e328"]:::root
  n0001e810["tournament_type_4_start_deff_0x22_status_0x40\n0x0001e810"]:::root
  n01000d58["player_init_flags_0x4a_0x4b_dword_2111ce0_0x1e848\n0x01000d58"]:::root
  n01001880["player_dword_02111cf8_from_adj_0x46\n0x01001880"]:::root
  n0100414c["tasks_0xac_0xae_end_return_1_b\n0x0100414c"]:::root
  n0100415c["tasks_0xac_0xae_end_return_1_a\n0x0100415c"]:::root
  n01005e98["start_task_0x99_LAB_01005e80_return_1\n0x01005e98"]:::root
  n01006138["sound_0x24_wait_task_sleep_0x7c_snd_0x4b\n0x01006138"]:::root
  n01006200["FUN_0000ff00_6_0xea6_start_task_0x9b\n0x01006200"]:::root
  n01007b40["start_task_0x5f_when_000180c8\n0x01007b40"]:::root
  n01007b74["if_FUN_00018090_FUN_00018204_0_deff_0x36\n0x01007b74"]:::root
  n01008528["lamp_0x35_set_task_0x61_audit_0x9e\n0x01008528"]:::root
  n01008684["if_lamp_layer_0x35_active_end_it_start_task_0x62\n0x01008684"]:::root
  n0100c8dc["flag_0x25_clear_kill_0xbb_0xbc_if_0100be84\n0x0100c8dc"]:::root
  n0100e768["flag_0x29_clear_kill_0xbf_0xc0_if_0100dec0\n0x0100e768"]:::root
  n0100fea0["game_flag_clear_0x3c_return_1\n0x0100fea0"]:::root
  n01010428["call_010103f8_return_1\n0x01010428"]:::root
  n01023130["call_01023048_return_1_b\n0x01023130"]:::root
  n01023140["call_01023048_return_1_a\n0x01023140"]:::root
  n01023418["award_records_reset_for_player\n0x01023418"]:::root
  n010248b0["call_01008528_return_1\n0x010248b0"]:::root
  n01024924["start_task_0x5f_return_1\n0x01024924"]:::root
  n01027fc4["flag_0x1f_clear_kill_0xb7_0xb8_if_010276e0\n0x01027fc4"]:::root
  n0102a0a8["flag_0x22_clear_kill_0xb9_0xba_if_01029754\n0x0102a0a8"]:::root
  n0102b898["call_each_object_method_0x94_list_000315f0\n0x0102b898"]:::root
  n0102d1ec["player_dword_02112054_3000_or_clear_flag_0x40\n0x0102d1ec"]:::root
  n0102d244["super_pops_level_reset\n0x0102d244"]:::root
  n0102e8f8["player_byte_0211208f_from_adj_0x52\n0x0102e8f8"]:::root
  n010313cc["switch_timeouts_add_for_switch\n0x010313cc"]:::root
  n01031420["switch_timeouts_expire_for_switch\n0x01031420"]:::root
  n01031470["switch_timeout_dispatch\n0x01031470"]:::root
  n01031518["side_choice_start_task_0xb2\n0x01031518"]:::root
  n01031590["value_250k_plus_25k_x_byte_021120cf\n0x01031590"]:::root
  n010315e0["value_350k_plus_25k_x_byte_021120d3\n0x010315e0"]:::root
  n01031630["skill_shot_top_lane_hit\n0x01031630"]:::root
  n0103177c["start_task_0xb4_clear_timeout_3140c\n0x0103177c"]:::root
  n010317cc["value_500k_plus_100k_x_byte_021120d7\n0x010317cc"]:::root
  n01031848["super_skill_shot_hit\n0x01031848"]:::root
  n010318cc["mode_bytes_021120cf_d3_d7_reset\n0x010318cc"]:::root
  n01031928["skill_shot_arm\n0x01031928"]:::root
  n0103196c["side_choice_cursor_shift_down\n0x0103196c"]:::root
  n010319b0["side_choice_cursor_shift_up\n0x010319b0"]:::root
  n01031a04["lamp_bits_two_arrays_apply_by_index_x2_0x3570c\n0x01031a04"]:::root
  n01031aa4["deff_042_body_leff_0x5d_snd_0x165\n0x01031aa4"]:::root
  n01032484["player_word_21120dc_set_0x9c4_or_clear_flag_1c\n0x01032484"]:::root
  n010324dc["player_byte_02112103_clear_flag_4c\n0x010324dc"]:::root
  n01033488["award_audit_0x42_mode_level5_start_all_modes\n0x01033488"]:::root
  n010359d4["if_adj_0x56_is_1_call_010359f4\n0x010359d4"]:::root
  n01035af0["wizard_requirement_set\n0x01035af0"]:::root
  n0103621c["wizard_clear_word_021121bc_all_players\n0x0103621c"]:::root
  n0103686c["flag_3e_end_when_01036590\n0x0103686c"]:::root
  n0103b39c["serve_ball\n0x0103b39c"]:::root
  n0103bd5c["test_game_flags_0xd_0xc_then_39de0_param_DAT_31628\n0x0103bd5c"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n00006eb8["nop_stub\n0x00006eb8"]:::gen
  n0000e714["noop_bit0_check\n0x0000e714"]:::gen
  n0000e3dc["hook_node_alloc_fatal_halt_5\n0x0000e3dc"]:::gen
  n00006da8["event_hook_add\n0x00006da8"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n000179dc["post_events_0x0a_0x0b_flag_from_0000d8ac\n0x000179dc"]:::gen
  n0000b4b0["task_set_id\n0x0000b4b0"]:::named
  n0000b7e4["effect_tasks_kill_by_id\n0x0000b7e4"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n0000abe8["task_create_with_arg\n0x0000abe8"]:::gen
  n00017b24["tasks_0x31_to_0x32_running\n0x00017b24"]:::gen
  n0103b4ac["serve_ball_2_when_device_ready\n0x0103b4ac"]:::gen
  n000209b4["deff_start\n0x000209b4"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n000182ac["extra_ball_event_0x22_post_and_lamp_update\n0x000182ac"]:::gen
  n0001803c["player_count_below_adj_0x1a\n0x0001803c"]:::gen
  n0001caf0["score_add\n0x0001caf0"]:::named
  n000183ac["extra_ball_lamp_refresh_from_DAT_30e9a\n0x000183ac"]:::gen
  n0002fd80["memset\n0x0002fd80"]:::named
  n00018644["all_list_records_checksum_ok\n0x00018644"]:::gen
  n00018ab4["for_each_id_in_list_call_vtable_object_tables_0x30bd8_0x30bcc\n0x00018ab4"]:::gen
  n0001855c["list_length_u16_terminated_table_040cfc64\n0x0001855c"]:::gen
  n00006e50["event_post\n0x00006e50"]:::named
  n0001e994["player_byte_021109f3_get\n0x0001e994"]:::gen
  n0000ba94["random_below\n0x0000ba94"]:::named
  n00000afc["audit_get\n0x00000afc"]:::named
  n0002d1b4["udiv32\n0x0002d1b4"]:::gen
  n0001cacc["player_word_021109e4\n0x0001cacc"]:::gen
  n00004f78["error_log\n0x00004f78"]:::named
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n00020be4["deff_stop\n0x00020be4"]:::named
  n00025e6c["call_00025e30_for_0_to_7\n0x00025e6c"]:::gen
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n00005870["for_each_record_0x40cf458_mask_param_call_5810\n0x00005870"]:::gen
  n0001aae4["ball_number_checked_32439\n0x0001aae4"]:::gen
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n0000b534["task_get_flags\n0x0000b534"]:::gen
  n0000b56c["task_set_flags\n0x0000b56c"]:::gen
  n00006668["call_000065c4_for_each_0_to_3145c\n0x00006668"]:::gen
  n0001cb0c["score_add_player\n0x0001cb0c"]:::named
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n0001a110["wait_until_status_bit_0x100_clear\n0x0001a110"]:::gen
  n00001200["nvram_clear_flagged_records_table_40cbe6c\n0x00001200"]:::gen
  n00000a84["starts_deff_1_leff_1\n0x00000a84"]:::named
  n00018284["dec_counter_31614_min_0\n0x00018284"]:::gen
  n0001aacc["current_player_FUN_0001aa9c\n0x0001aacc"]:::gen
  n000043c8["scan_array_back_to_last_nonzero_entry\n0x000043c8"]:::gen
  n0001aa74["set_current_player\n0x0001aa74"]:::named
  n0000d464["switch_bit_test_36902\n0x0000d464"]:::gen
  n000064f0["call_000064ac_for_each_0_to_3145c_if_31458\n0x000064f0"]:::gen
  n00003650["init_tables_then_loop_players_3330\n0x00003650"]:::gen
  n0000aa04["task_create\n0x0000aa04"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n0001d668["player_count_below_adj_0x16\n0x0001d668"]:::gen
  n000041a0["lookup_3c60_then_3d40\n0x000041a0"]:::gen
  n00019378["set_375cc_add_375d0_adj_0x2c\n0x00019378"]:::gen
  n0000d8c4["switch_timeout_expire_314d8\n0x0000d8c4"]:::gen
  n0000d2d4["switch_record_get\n0x0000d2d4"]:::gen
  n00009ec8["nvram_unlock\n0x00009ec8"]:::named
  n0002fea8["strncpy\n0x0002fea8"]:::gen
  n0001e8c0["tournament_get_type\n0x0001e8c0"]:::named
  n0001ec30["tournament_get\n0x0001ec30"]:::named
  n010017fc["side_byte_from_choice_word\n0x010017fc"]:::gen
  n010049a8["tasks_0xac_0xae_end_when_0100462c\n0x010049a8"]:::gen
  n000255d4["sound_is_playing\n0x000255d4"]:::gen
  n00025854["sound_channel_arg_by_id\n0x00025854"]:::gen
  n0000e264 --> n00006eb8
  n0000e264 --> n0000e714
  n0000e264 --> n0000e3dc
  n0000e264 --> n00006da8
  n00017a28 --> n00007c10
  n00017a28 --> n0000acfc
  n00017a28 --> n000179dc
  n00017a28 --> n0000b4b0
  n00017a28 --> n0000b7e4
  n00017acc --> n00000340
  n00017acc --> n0000ab4c
  n00017b3c --> n0000af20
  n00017b3c --> n0000abe8
  n00017b3c --> n00017b24
  n00017b3c --> n0103b4ac
  n00017b3c --> n000209b4
  n00017b3c --> n00007c10
  n00017b3c --> n00000c3c
  n00018090 --> n0001aa40
  n000180c8 --> n0001aa40
  n000180c8 --> n000182ac
  n00018170 --> n0001803c
  n00018170 --> n0001caf0
  n00018170 --> n0001aa40
  n00018170 --> n00000c3c
  n00018170 --> n000183ac
  n00018204 --> n0001aa40
  n00018204 --> n00018170
  n00018204 --> n000182ac
  n00018d54 --> n0002fd80
  n00018d54 --> n00018644
  n00018d54 --> n00018ab4
  n00018d54 --> n0001855c
  n00018d54 --> n00006e50
  n00018d54 --> n000209b4
  n00018d54 --> n0000acfc
  n00018d54 --> n00000340
  n00019668 --> n00000340
  n00019668 --> n0001e994
  n00019668 --> n0000ba94
  n00019668 --> n00000afc
  n00019668 --> n0002d1b4
  n00019668 --> n0001a94c
  n00019668 --> n0001cacc
  n00019668 --> n00004f78
  n00019668 --> n000209b4
  n00019668 --> n0000acfc
  n00019c64 --> n00006e50
  n00019c64 --> n00020a90
  n00019c64 --> n00005a38
  n00019c64 --> n00005a88
  n00019c64 --> n00020be4
  n00019c64 --> n00025e6c
  n00019c64 --> n0000ae1c
  n00019c64 --> n00005870
  n00019c64 --> n00019d30
  n00019d30 --> n00006e50
  n00019d30 --> n0000ae1c
  n00019d30 --> n0001aae4
  n00019d30 --> n00005b58
  n00019d30 --> n00005870
  n00019d30 --> n000209b4
  n00019d30 --> n0001aa40
  n00019d30 --> n00007c10
  n00019d30 --> n0103b39c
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
  n0001a144 --> n00006e50
  n0001a144 --> n0001a110
  n0001a144 --> n0000ae1c
  n0001a144 --> n00025e6c
  n0001a144 --> n00001200
  n0001a144 --> n00018d54
  n0001a144 --> n00000a84
  n0001a94c --> n00004f78
  n0001aa40 --> n00004f78
  n0001abb4 --> n00006e50
  n0001abb4 --> n00018284
  n0001abb4 --> n00005a88
  n0001abb4 --> n00005a38
  n0001abb4 --> n0001aa40
  n0001abb4 --> n0001aacc
  n0001abb4 --> n000043c8
  n0001abb4 --> n0001aa74
  n0001cce0 --> n00004f78
  n0001d534 --> n0000d464
  n0001d534 --> n0000b248
  n0001d534 --> n00006e50
  n0001d534 --> n000064f0
  n0001d534 --> n00003650
  n0001d534 --> n0000ae1c
  n0001d534 --> n0000aa04
  n0001d534 --> n000209b4
  n0001d534 --> n00007c10
  n0001d534 --> n000251f4
  n0001d7a0 --> n0002fd80
  n0001d7a0 --> n0001d668
  n0001d7a0 --> n0001caf0
  n0001d7a0 --> n00000340
  n0001d7a0 --> n000041a0
  n0001d7a0 --> n00019378
  n0001d7a0 --> n0001aa40
  n0001d7a0 --> n00000c3c
  n0001da38 --> n00000340
  n0001da8c --> n0001da38
  n0001da8c --> n00000340
  n0001da8c --> n00006e50
  n0001da8c --> n000209b4
  n0001da8c --> n00007c10
  n0001da8c --> n000251f4
  n0001da8c --> n0001db40
  n0001db40 --> n0001da38
  n0001db40 --> n00006e50
  n0001db40 --> n00000c3c
  n0001db40 --> n0000d8c4
  n0001db40 --> n00006668
  n0001db40 --> n0000ae1c
  n0001db40 --> n000209b4
  n0001db40 --> n00007c10
  n0001db40 --> n000251f4
  n0001dc14 --> n0000acfc
  n0001dc14 --> n0001da8c
  n0001dc14 --> n0001db40
  n0001dc14 --> n0000d2d4
  n0001e328 --> n0002fd80
  n0001e328 --> n0001a94c
  n0001e328 --> n0001cacc
  n0001e328 --> n00006e50
  n0001e328 --> n000209b4
  n0001e328 --> n0000acfc
  n0001e328 --> n00020a90
  n0001e328 --> n00009ec8
  n0001e328 --> n0002fea8
  n0001e810 --> n0001e8c0
  n0001e810 --> n0001e994
  n0001e810 --> n0001ec30
  n0001e810 --> n0001e328
  n0001e810 --> n000209b4
  n0001e810 --> n0000acfc
  n0001e810 --> n00020a90
  n0001e810 --> n00009ec8
  n01000d58 --> n00005b58
  n01000d58 --> n0001aa40
  n01000d58 --> n00005a38
  n01001880 --> n00000340
  n01001880 --> n0001aa40
  n01001880 --> n010017fc
  n0100414c --> n010049a8
  n0100415c --> n010049a8
  n01005e98 --> n0000ab4c
  n01006138 --> n000255d4
  n01006138 --> n000251f4
  n01006138 --> n0000acfc
  n01006138 --> n00025854
  n01007b40 --> n000180c8
  n01007b40 --> n0000ab4c
  n01007b74 --> n00018090
  n01007b74 --> n00018204
  n01007b74 --> n000209b4
  n01008528 --> n0000ab4c
  n01008528 --> n00000c3c
  n01008684 --> n0001d7a0
  n0100c8dc --> n00005a38
  n0100c8dc --> n0000af20
  n0100e768 --> n00005a38
  n0100e768 --> n0000af20
  n0100fea0 --> n00005a38
  n01023418 --> n00005b58
  n01023418 --> n0001aa40
  n01023418 --> n00005a38
  n010248b0 --> n01008528
  n01024924 --> n01007b40
  n01027fc4 --> n00005a38
  n01027fc4 --> n0000af20
  n0102a0a8 --> n00005a38
  n0102a0a8 --> n0000af20
  n0102d1ec --> n00005b58
  n0102d1ec --> n0001aa40
  n0102d1ec --> n00005a38
  n0102d244 --> n0001aa40
  n0102e8f8 --> n00000340
  n0102e8f8 --> n0001aa40
  n01031518 --> n0000aa04
  n01031518 --> n00005a38
  n01031590 --> n0001aa40
  n010315e0 --> n0001aa40
  n01031630 --> n00005b58
  n01031630 --> n0001caf0
  n01031630 --> n0001aa40
  n01031630 --> n000209b4
  n0103177c --> n0000aa04
  n010317cc --> n0001aa40
  n01031848 --> n010317cc
  n01031848 --> n0001caf0
  n01031848 --> n0000ab4c
  n01031848 --> n0001aa40
  n010318cc --> n0001aa40
  n01031928 --> n01031518
  n0103196c --> n00005a88
  n010319b0 --> n00005a88
  n01031a04 --> n0000acfc
  n01031aa4 --> n00007c10
  n01031aa4 --> n000251f4
  n01032484 --> n00005b58
  n01032484 --> n0001aa40
  n01032484 --> n00005a38
  n010324dc --> n0001aa40
  n010324dc --> n00005a38
  n01033488 --> n00000c3c
  n010359d4 --> n00000340
  n01035af0 --> n0001aa40
  n01035af0 --> n00000340
  n01035af0 --> n00005b58
  n01035af0 --> n00005a88
  n01035af0 --> n01007b40
  n01035af0 --> n00000c3c
  n01035af0 --> n00004f78
  n0103686c --> n00005a38
  n0103686c --> n0000ae1c
  n0103b39c --> n00006e50
  n0103b39c --> n00017acc
  n0103b39c --> n0000ab4c
  n0103bd5c --> n00005b58
  n0105233c --> n0002d1b4
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
