# Mode diagram: allspark_and_energon

**Visual diagram: [mode_allspark_and_energon.svg](mode_allspark_and_energon.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 150 nodes (63 roots = functions containing the addresses cited by `rom/rules/modes/allspark_and_energon.md`), 247 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n0000bae8["bag_weighted_pick\n0x0000bae8"]:::root
  n0000bc2c["bag_run_award\n0x0000bc2c"]:::root
  n00017ea0["is_adj_0x2a_eq_1_or_game_flag_0xf\n0x00017ea0"]:::root
  n01000e44["bonus_multiplier_add\n0x01000e44"]:::root
  n01001a70["bumblebee_letter_hit\n0x01001a70"]:::root
  n01002f0c["combo_shot\n0x01002f0c"]:::root
  n01003a64["sounds_0x27c_0x27d_when_010038c4\n0x01003a64"]:::root
  n010047b8["fast_scoring_switch_hook\n0x010047b8"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n01006760["six_mode_tests_or\n0x01006760"]:::root
  n010067bc["any_timed_mode_running\n0x010067bc"]:::root
  n01007b40["start_task_0x5f_when_000180c8\n0x01007b40"]:::root
  n01008528["lamp_0x35_set_task_0x61_audit_0x9e\n0x01008528"]:::root
  n0100a754["if_not_attract_FUN_0000d464_task30_then_01039ad8\n0x0100a754"]:::root
  n0100a788["mode_switch_case_2_status_0x310_audit_0x45_init_chain\n0x0100a788"]:::root
  n0100af0c["megatron_lock_completion\n0x0100af0c"]:::root
  n0100c430["megatron_mb_a_hit\n0x0100c430"]:::root
  n0100e29c["megatron_mb_d_hit\n0x0100e29c"]:::root
  n0100fff0["wizard_side_mode_start\n0x0100fff0"]:::root
  n01010174["wizard_side_mode_hit\n0x01010174"]:::root
  n01020074["check_mode_record_score_x_0101fd34_deff_0x5b\n0x01020074"]:::root
  n01022ca8["battle_move_lit_allowed\n0x01022ca8"]:::root
  n01023494["shot_multipliers_lightable\n0x01023494"]:::root
  n010236e8["shot_multipliers_light\n0x010236e8"]:::root
  n01023fc8["allspark_game_start\n0x01023fc8"]:::root
  n0102402c["allspark_bank_add\n0x0102402c"]:::root
  n01024058["player_byte_2111f4f_nonzero\n0x01024058"]:::root
  n01024388["FUN_01006350_0x34_0xea6_0x9f\n0x01024388"]:::root
  n010243b4["allspark_mystery_award\n0x010243b4"]:::root
  n01024808["zero_if_u16_2111f48_equals_arg\n0x01024808"]:::root
  n01024924["start_task_0x5f_return_1\n0x01024924"]:::root
  n01024a60["multiball_start_with_flag_0x14\n0x01024a60"]:::root
  n01024b14["combine_timed_mode_progress_calls_0101cbc0_01015ee0_0101af10_0101245c\n0x01024b14"]:::root
  n01024e90["call_010325bc_return_1\n0x01024e90"]:::root
  n01024f24["mode_hooks_register_0x351cc_event_0x26_leff_rule\n0x01024f24"]:::root
  n01024fe8["set_flag_0x48_u16_2111f54_0x145_unless_set\n0x01024fe8"]:::root
  n01027b74["optimus_mb_a_hit\n0x01027b74"]:::root
  n01029bf4["optimus_mb_d_hit\n0x01029bf4"]:::root
  n0102c624["pops_grow\n0x0102c624"]:::root
  n0102c8a4["game_flag_0x4d_test\n0x0102c8a4"]:::root
  n0102d31c["super_pops_light\n0x0102d31c"]:::root
  n0102e9c0["twobank_hit\n0x0102e9c0"]:::root
  n010308a8["store_disabled_switch_mask_for_player\n0x010308a8"]:::root
  n01030908["player_byte_021120cb_clear_store_switch_mask\n0x01030908"]:::root
  n01030934["energon_set_value\n0x01030934"]:::root
  n0103096c["no_multiball_running\n0x0103096c"]:::root
  n01030984["sleep_0x3e_then_call_01006ae0_0x25f_0x47\n0x01030984"]:::root
  n010309a4["energon_hit\n0x010309a4"]:::root
  n01030f80["lamps_040c7630_update\n0x01030f80"]:::root
  n010312e4["mode_hooks_register_0x356d4_event_0x26_timer_node\n0x010312e4"]:::root
  n01032280["game_flag_0x4c_test\n0x01032280"]:::root
  n010325bc["start_mode_player_dwords_0x21120ec_0x21120fb_game_flag_0x4c_task_99\n0x010325bc"]:::root
  n01032d2c["score_add_unless_attract\n0x01032d2c"]:::root
  n01032f8c["switch_handler_by_byte_0x34_task_0x3f_0x40_0x41_task_0x53\n0x01032f8c"]:::root
  n01033a28["award_group0_score_0x456\n0x01033a28"]:::root
  n01033a64["award_group1_score_0x456\n0x01033a64"]:::root
  n01033aa0["award_group2_score_0x456\n0x01033aa0"]:::root
  n01033adc["award_audit_0x47_score_0x1e\n0x01033adc"]:::root
  n01033d3c["start_modes_level3_unless_tasks_0x4e_0x54\n0x01033d3c"]:::root
  n010363ec["wizard_mb_start\n0x010363ec"]:::root
  n010365c4["wizard_mb_hit\n0x010365c4"]:::root
  n0103aff4["multiball_start_adding_balls\n0x0103aff4"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n0000e374["pointer_field_plus4_or_null\n0x0000e374"]:::gen
  n0000e3a0["array_get_checked\n0x0000e3a0"]:::gen
  n0000ba94["random_below\n0x0000ba94"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n00000340["adj_get\n0x00000340"]:::named
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n0001aa40["current_player\n0x0001aa40"]:::named
  n010018b4["return_true_a\n0x010018b4"]:::gen
  n0001caf0["score_add\n0x0001caf0"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n010039a0["double_scoring_start\n0x010039a0"]:::gen
  n010017fc["side_byte_from_choice_word\n0x010017fc"]:::gen
  n01002ac8["table_c5c7c_record\n0x01002ac8"]:::gen
  n01002b28["tasks_0x92_to_0x93_running\n0x01002b28"]:::gen
  n01023538["shot_multiplier_get\n0x01023538"]:::gen
  n00007c10["leff_start\n0x00007c10"]:::named
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n0000aa04["task_create\n0x0000aa04"]:::named
  n010038c4["tasks_0xc3_to_0xc4_running\n0x010038c4"]:::gen
  n000251f4["snd_play\n0x000251f4"]:::named
  n0100462c["tasks_0xac_to_0xae_running\n0x0100462c"]:::gen
  n01004050["record_accessor_0c5da0_x3\n0x01004050"]:::gen
  n01004080["store_disabled_switch_mask_01004080\n0x01004080"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n01019058["game_flag_0x1e_test\n0x01019058"]:::gen
  n01027698["game_flag_0x1f_test\n0x01027698"]:::gen
  n0102970c["game_flag_0x22_test\n0x0102970c"]:::gen
  n0101906c["flag_0x1e_or_tasks_0xa9_running\n0x0101906c"]:::gen
  n010276ac["flag_0x1f_or_tasks_0xb7_running\n0x010276ac"]:::gen
  n01029720["flag_0x22_or_tasks_0xb9_running\n0x01029720"]:::gen
  n01017780["task_0x9c_running\n0x01017780"]:::gen
  n0101e2c8["task_0x9e_running\n0x0101e2c8"]:::gen
  n0101c8a4["task_0xa0_running\n0x0101c8a4"]:::gen
  n000180c8["stat_counter_increment\n0x000180c8"]:::gen
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n000077a0["lamp_set_bit_banks\n0x000077a0"]:::gen
  n00007814["lamp_set_bit\n0x00007814"]:::gen
  n0000d464["switch_bit_test_36902\n0x0000d464"]:::gen
  n01039ad8["dispatch_table_040d181c_handler_0x31634\n0x01039ad8"]:::gen
  n010237ac["deff_0x32_for_award_record\n0x010237ac"]:::gen
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n0100ae6c["megatron_lock_gate\n0x0100ae6c"]:::gen
  n0100be84["flag_0x25_or_tasks_0xbb_to_0xbc_running\n0x0100be84"]:::gen
  n0100bdcc["record_accessor_0c63e4_x7\n0x0100bdcc"]:::gen
  n00025924["snd_call_sample_count\n0x00025924"]:::named
  n0100dec0["flag_0x29_or_tasks_0xbf_to_0xc0_running\n0x0100dec0"]:::gen
  n0100dd94["record_accessor_0c65dc_x8\n0x0100dd94"]:::gen
  n0100ff80["side_mode_gate\n0x0100ff80"]:::named
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n01035af0["wizard_requirement_set\n0x01035af0"]:::gen
  n0100ff6c["game_flag_0x3c_test\n0x0100ff6c"]:::gen
  n0100feb4["record_accessor_0c66e0_x6\n0x0100feb4"]:::gen
  n0100fee8["allspark_all_six_counters_reached\n0x0100fee8"]:::named
  n0101fdac["clu_start_allowed_and_player_side_mask_0x2111ebc_nibbles\n0x0101fdac"]:::gen
  n0101fcb4["record_accessor_0c6d00_x5\n0x0101fcb4"]:::gen
  n01022f64["any_battle_running\n0x01022f64"]:::gen
  n010363b4["wizard_multiball_gate\n0x010363b4"]:::gen
  n0000aaf8["task_create_if_not_running\n0x0000aaf8"]:::gen
  n01006350["loop_deff_start_with_callbacks_param_4_5\n0x01006350"]:::gen
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n01000f18["bonus_multiplier_get\n0x01000f18"]:::gen
  n0102c54c["player_dword_02112054_get\n0x0102c54c"]:::gen
  n01017a78["timed_battle_add_seconds_0x9c\n0x01017a78"]:::gen
  n0101e528["timed_battle_add_seconds_0x9e\n0x0101e528"]:::gen
  n000177a4["leff_rule_dtor\n0x000177a4"]:::named
  n00006eb8["nop_stub\n0x00006eb8"]:::gen
  n00006da8["event_hook_add\n0x00006da8"]:::named
  n00017748["timer_node_init_vtable_0x33dfc\n0x00017748"]:::gen
  n01024fe0["game_flag_set_0x48\n0x01024fe0"]:::gen
  n010276e0["flag_0x1f_or_tasks_0xb7_to_0xb8_running\n0x010276e0"]:::gen
  n01027628["record_accessor_0c729c_x7\n0x01027628"]:::gen
  n01029754["flag_0x22_or_tasks_0xb9_0xba_running\n0x01029754"]:::gen
  n01029670["record_accessor_0c7400_x7\n0x01029670"]:::gen
  n0102c56c["pop_value_grow\n0x0102c56c"]:::gen
  n0102d270["super_pops_value\n0x0102d270"]:::gen
  n0102d2bc["super_pops_hits\n0x0102d2bc"]:::gen
  n0102e994["no_multiball_no_timed_mode\n0x0102e994"]:::gen
  n01004394["fast_scoring_start\n0x01004394"]:::gen
  n0102e88c["fast_scoring_set_hits_needed\n0x0102e88c"]:::gen
  n0000d480["sw_is_disabled\n0x0000d480"]:::named
  n01006ae0["snd_play_once_if_no_multiball_task_0x96_sets_game_flag\n0x01006ae0"]:::gen
  n00007714["lamp_clear_bit_banks_and_blink\n0x00007714"]:::gen
  n00017728["timer_node_reset_vtable_0x33e1c\n0x00017728"]:::gen
  n00017500["timer_node_init_cb_0x33e1c_queue_alloc_fatal_halt_5\n0x00017500"]:::gen
  n01032510["mode_value_from_byte_02112103\n0x01032510"]:::gen
  n0000bae8 --> n0000e374
  n0000bae8 --> n0000e3a0
  n0000bae8 --> n0000ba94
  n0000bc2c --> n0000e3a0
  n0000bc2c --> n00000c3c
  n00017ea0 --> n00000340
  n00017ea0 --> n00005b58
  n01000e44 --> n0001aa40
  n01001a70 --> n010018b4
  n01001a70 --> n0001aa40
  n01001a70 --> n0001caf0
  n01001a70 --> n000209b4
  n01001a70 --> n010039a0
  n01001a70 --> n010017fc
  n01002f0c --> n01002ac8
  n01002f0c --> n01002b28
  n01002f0c --> n01023538
  n01002f0c --> n0001aa40
  n01002f0c --> n0001caf0
  n01002f0c --> n00007c10
  n01002f0c --> n00000c3c
  n01002f0c --> n0000af20
  n01002f0c --> n0000aa04
  n01003a64 --> n010038c4
  n01003a64 --> n000251f4
  n010047b8 --> n0100462c
  n010047b8 --> n01004050
  n010047b8 --> n01004080
  n010047b8 --> n0001aa40
  n010047b8 --> n00007c10
  n010047b8 --> n0000b248
  n010047b8 --> n0000aa04
  n01006704 --> n01019058
  n01006704 --> n01027698
  n01006704 --> n0102970c
  n01006760 --> n0101906c
  n01006760 --> n010276ac
  n01006760 --> n01029720
  n010067bc --> n01017780
  n010067bc --> n0101e2c8
  n010067bc --> n0101c8a4
  n01007b40 --> n000180c8
  n01007b40 --> n0000ab4c
  n01007b40 --> n00017650
  n01008528 --> n000077a0
  n01008528 --> n00007814
  n01008528 --> n0000ab4c
  n01008528 --> n00000c3c
  n0100a754 --> n0000d464
  n0100a754 --> n01039ad8
  n0100a788 --> n00000c3c
  n0100a788 --> n010237ac
  n0100a788 --> n010365c4
  n0100a788 --> n01010174
  n0100a788 --> n0000b2ac
  n0100a788 --> n0000acfc
  n0100a788 --> n000251f4
  n0100a788 --> n00007c10
  n0100af0c --> n0100ae6c
  n0100af0c --> n0001aa40
  n0100af0c --> n00000c3c
  n0100af0c --> n000209b4
  n0100af0c --> n00007c10
  n0100af0c --> n000251f4
  n0100af0c --> n0001caf0
  n0100af0c --> n00017650
  n0100c430 --> n0100be84
  n0100c430 --> n0100bdcc
  n0100c430 --> n01023538
  n0100c430 --> n0001caf0
  n0100c430 --> n0001aa40
  n0100c430 --> n000209b4
  n0100c430 --> n00025924
  n0100c430 --> n00000c3c
  n0100e29c --> n0100dec0
  n0100e29c --> n0100dd94
  n0100e29c --> n01023538
  n0100e29c --> n0001aa40
  n0100e29c --> n0001caf0
  n0100e29c --> n000209b4
  n0100e29c --> n00025924
  n0100e29c --> n00000c3c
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
  n01020074 --> n0101fdac
  n01020074 --> n0101fcb4
  n01020074 --> n01023538
  n01020074 --> n0001aa40
  n01020074 --> n0001caf0
  n01020074 --> n000209b4
  n01020074 --> n00007c10
  n01022ca8 --> n01006704
  n01022ca8 --> n01022f64
  n01022ca8 --> n0100ff6c
  n01022ca8 --> n0100ff80
  n01022ca8 --> n010363b4
  n01023494 --> n0001aa40
  n01023494 --> n0000b248
  n010236e8 --> n01023494
  n010236e8 --> n0001aa40
  n010236e8 --> n0000b248
  n010236e8 --> n0000aaf8
  n010236e8 --> n00017650
  n01023fc8 --> n0001aa40
  n0102402c --> n0001aa40
  n0102402c --> n00017650
  n01024058 --> n0001aa40
  n01024388 --> n01006350
  n010243b4 --> n01024058
  n010243b4 --> n0000b248
  n010243b4 --> n0000ae1c
  n010243b4 --> n0000bae8
  n010243b4 --> n0000aa04
  n010243b4 --> n0000bc2c
  n010243b4 --> n01000f18
  n010243b4 --> n0102c54c
  n010243b4 --> n0001aa40
  n01024808 --> n0001aa40
  n01024924 --> n01007b40
  n01024a60 --> n01006760
  n01024a60 --> n00005b58
  n01024a60 --> n0103aff4
  n01024a60 --> n00005a88
  n01024b14 --> n010067bc
  n01024b14 --> n00005b58
  n01024b14 --> n01017a78
  n01024b14 --> n0101e528
  n01024b14 --> n00005a88
  n01024e90 --> n010325bc
  n01024f24 --> n000177a4
  n01024f24 --> n00006eb8
  n01024f24 --> n00006da8
  n01024f24 --> n00017748
  n01024fe8 --> n00005b58
  n01024fe8 --> n01024fe0
  n01024fe8 --> n0001aa40
  n01027b74 --> n010276e0
  n01027b74 --> n01027628
  n01027b74 --> n01023538
  n01027b74 --> n0001aa40
  n01027b74 --> n0001caf0
  n01027b74 --> n000209b4
  n01027b74 --> n00025924
  n01027b74 --> n00000c3c
  n01029bf4 --> n01029754
  n01029bf4 --> n01029670
  n01029bf4 --> n01023538
  n01029bf4 --> n0001aa40
  n01029bf4 --> n0001caf0
  n01029bf4 --> n000209b4
  n01029bf4 --> n00025924
  n01029bf4 --> n00000c3c
  n0102c624 --> n0102c56c
  n0102c624 --> n0001aa40
  n0102c624 --> n0001caf0
  n0102c624 --> n00000c3c
  n0102c624 --> n000209b4
  n0102c8a4 --> n00005b58
  n0102d31c --> n0102d270
  n0102d31c --> n0001aa40
  n0102d31c --> n0102d2bc
  n0102d31c --> n00005a88
  n0102d31c --> n0000aa04
  n0102d31c --> n00000c3c
  n0102e9c0 --> n0102e994
  n0102e9c0 --> n00007c10
  n0102e9c0 --> n000251f4
  n0102e9c0 --> n0001caf0
  n0102e9c0 --> n0000b248
  n0102e9c0 --> n0001aa40
  n0102e9c0 --> n01004394
  n0102e9c0 --> n0102e88c
  n0102e9c0 --> n000209b4
  n010308a8 --> n0000d480
  n010308a8 --> n0001aa40
  n01030908 --> n0001aa40
  n01030908 --> n010308a8
  n0103096c --> n01006704
  n01030984 --> n0000acfc
  n01030984 --> n01006ae0
  n010309a4 --> n0103096c
  n010309a4 --> n00007c10
  n010309a4 --> n000251f4
  n010309a4 --> n0001caf0
  n010309a4 --> n0000b248
  n010309a4 --> n0001aa40
  n010309a4 --> n010308a8
  n010309a4 --> n01030934
  n010309a4 --> n000209b4
  n01030f80 --> n0103096c
  n01030f80 --> n0001aa40
  n01030f80 --> n00007714
  n01030f80 --> n000077a0
  n010312e4 --> n00017728
  n010312e4 --> n00006eb8
  n010312e4 --> n00006da8
  n010312e4 --> n00017500
  n01032280 --> n00005b58
  n010325bc --> n01032510
  n010325bc --> n0001aa40
  n010325bc --> n00005a88
  n010325bc --> n0000aa04
  n010325bc --> n00000c3c
  n01032d2c --> n0001caf0
  n01032f8c --> n0000aaf8
  n01032f8c --> n0000b248
  n01032f8c --> n00000c3c
  n01033a28 --> n010047b8
  n01033a28 --> n01003a64
  n01033a28 --> n010309a4
  n01033a64 --> n010047b8
  n01033a64 --> n01003a64
  n01033a64 --> n010309a4
  n01033aa0 --> n010047b8
  n01033aa0 --> n01003a64
  n01033aa0 --> n010309a4
  n01033adc --> n00000c3c
  n01033adc --> n010047b8
  n01033adc --> n01003a64
  n01033d3c --> n0000b248
  n01033d3c --> n010237ac
  n01033d3c --> n01029bf4
  n01033d3c --> n0100e29c
  n010363ec --> n010363b4
  n010363ec --> n01006704
  n010363ec --> n00005a88
  n010363ec --> n0001aa40
  n010363ec --> n00000c3c
  n010363ec --> n01023538
  n010363ec --> n0001caf0
  n010365c4 --> n01023538
  n010365c4 --> n0001caf0
  n010365c4 --> n000209b4
  n010365c4 --> n00000c3c
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
