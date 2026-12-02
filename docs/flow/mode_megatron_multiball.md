# Mode diagram: megatron_multiball

**Visual diagram: [mode_megatron_multiball.svg](mode_megatron_multiball.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 103 nodes (33 roots = functions containing the addresses cited by `rom/rules/modes/megatron_multiball.md`), 155 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n0002fef0["vsprintf\n0x0002fef0"]:::root
  n01002f0c["combo_shot\n0x01002f0c"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n0100a1f8["max_of_active_multiball_counts_capped_by_0103a120\n0x0100a1f8"]:::root
  n0100a31c["level6_start_modes_score_0x1400_unless_task_0x4f\n0x0100a31c"]:::root
  n0100a3b8["mode_switch_case_2_status_0x316_start_chain\n0x0100a3b8"]:::root
  n0100ab5c["player_dwords_2111d58_0x294_2111d68_0x297_clear_78_88\n0x0100ab5c"]:::root
  n0100acb4["megatron_lock_state_init\n0x0100acb4"]:::root
  n0100ad70["megatron_level_up\n0x0100ad70"]:::root
  n0100ada4["megatron_game_start\n0x0100ada4"]:::root
  n0100ae6c["megatron_lock_gate\n0x0100ae6c"]:::root
  n0100af0c["megatron_lock_completion\n0x0100af0c"]:::root
  n0100b0b8["player_byte_0x2111d4f_if_no_other_mode_running\n0x0100b0b8"]:::root
  n0100b130["megatron_lock_entry\n0x0100b130"]:::root
  n0100b2f0["deff_138_body_leff_0xa6_snd_0x292\n0x0100b2f0"]:::root
  n0100bf14["value_100000_100000a_25000b_cap_500000_34db0_34dac\n0x0100bf14"]:::root
  n0100bf70["double_of_0100bf14_cap_1000000\n0x0100bf70"]:::root
  n0100c024["scaled_value_table_040c6438_cap_min_1000000\n0x0100c024"]:::root
  n0100c200["megatron_mb_a_start\n0x0100c200"]:::root
  n0100c430["megatron_mb_a_hit\n0x0100c430"]:::root
  n0100c790["start_task_0x8b_arg_00034db4_unless_attract\n0x0100c790"]:::root
  n0100c814["flag_0x25_clear_start_task_0xbb_if_0100be3c\n0x0100c814"]:::root
  n0100c858["kill_tasks_0xbb_0xbc_set_flag_0x25\n0x0100c858"]:::root
  n0100cee0["gated_by_task_0x74_deff_0x45_of_0100be3c\n0x0100cee0"]:::root
  n0100e0bc["megatron_mb_d_start\n0x0100e0bc"]:::root
  n0100e29c["megatron_mb_d_hit\n0x0100e29c"]:::root
  n0100e798["deff_0x2b_when_state_3\n0x0100e798"]:::root
  n0100ee0c["gated_by_task_0x75_deff_0x4b_of_0100de78\n0x0100ee0c"]:::root
  n0100ff6c["game_flag_0x3c_test\n0x0100ff6c"]:::root
  n01024a60["multiball_start_with_flag_0x14\n0x01024a60"]:::root
  n010309a4["energon_hit\n0x010309a4"]:::root
  n01035af0["wizard_requirement_set\n0x01035af0"]:::root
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
  n0103a3c0["ball_device_field_0x15\n0x0103a3c0"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n0100ae4c["player_byte_2111d4f_get\n0x0100ae4c"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n010365c4["wizard_mb_hit\n0x010365c4"]:::gen
  n01010174["wizard_side_mode_hit\n0x01010174"]:::gen
  n01027b74["optimus_mb_a_hit\n0x01027b74"]:::gen
  n0000d464["switch_bit_test_36902\n0x0000d464"]:::gen
  n0100a294["count_true_FUN_0000d464_over_list_000313ac\n0x0100a294"]:::gen
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n0000ba94["random_below\n0x0000ba94"]:::named
  n0100be3c["game_flag_0x25_test\n0x0100be3c"]:::gen
  n0100de78["game_flag_0x29_test\n0x0100de78"]:::gen
  n000209b4["deff_start\n0x000209b4"]:::named
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n01033e30["game_fn_01033e30\n0x01033e30"]:::named
  n0000b598["object_slot_add_table_0x48_0x4c_error_log_0x12\n0x0000b598"]:::gen
  n00009888["wrapper_call_9818\n0x00009888"]:::gen
  n0001fb94["dmd_clear_fg_page\n0x0001fb94"]:::gen
  n00021660["text_printf_msg\n0x00021660"]:::named
  n000215ac["text_draw_msg_page\n0x000215ac"]:::named
  n00020220["deff_frame_sleep\n0x00020220"]:::named
  n0103a5ec["balls_in_play\n0x0103a5ec"]:::named
  n0103aec0["multiball_start\n0x0103aec0"]:::named
  n0100bcc0["shot_mask_state_init_group_1db4\n0x0100bcc0"]:::gen
  n0100c0f8["set_byte_34dac_1\n0x0100c0f8"]:::gen
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n0100be84["flag_0x25_or_tasks_0xbb_to_0xbc_running\n0x0100be84"]:::gen
  n0100bdcc["record_accessor_0c63e4_x7\n0x0100bdcc"]:::gen
  n00025924["snd_call_sample_count\n0x00025924"]:::named
  n0000aaf8["task_create_if_not_running\n0x0000aaf8"]:::gen
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n0100dcc0["shot_mask_state_init_group_1de4\n0x0100dcc0"]:::gen
  n0000abe8["task_create_with_arg\n0x0000abe8"]:::gen
  n0100dec0["flag_0x29_or_tasks_0xbf_to_0xc0_running\n0x0100dec0"]:::gen
  n0100dd94["record_accessor_0c65dc_x8\n0x0100dd94"]:::gen
  n0100de8c["flag_0x29_or_tasks_0xbf_running\n0x0100de8c"]:::gen
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n01006760["six_mode_tests_or\n0x01006760"]:::gen
  n0103aff4["multiball_start_adding_balls\n0x0103aff4"]:::gen
  n0103096c["no_multiball_running\n0x0103096c"]:::gen
  n010308a8["store_disabled_switch_mask_for_player\n0x010308a8"]:::gen
  n01030934["energon_set_value\n0x01030934"]:::gen
  n01035d00["wizard_requirements_done_count\n0x01035d00"]:::gen
  n01007b40["start_task_0x5f_when_000180c8\n0x01007b40"]:::gen
  n00004f78["error_log\n0x00004f78"]:::named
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
  n0100a1f8 --> n0103a3c0
  n0100a1f8 --> n01006704
  n0100a1f8 --> n0100ff6c
  n0100a1f8 --> n0000b248
  n0100a1f8 --> n0100ae4c
  n0100a1f8 --> n00000340
  n0100a31c --> n0000b248
  n0100a31c --> n010365c4
  n0100a31c --> n01010174
  n0100a31c --> n01027b74
  n0100a3b8 --> n0100a31c
  n0100a3b8 --> n0000d464
  n0100a3b8 --> n0100a294
  n0100a3b8 --> n0000acfc
  n0100a3b8 --> n0000b248
  n0100a3b8 --> n0000ae1c
  n0100a3b8 --> n000251f4
  n0100a3b8 --> n00007c10
  n0100ab5c --> n0001aa40
  n0100acb4 --> n0001aa40
  n0100ad70 --> n0001aa40
  n0100ad70 --> n0100acb4
  n0100ada4 --> n0001aa40
  n0100ada4 --> n00000340
  n0100ada4 --> n0100acb4
  n0100ada4 --> n0000ba94
  n0100ada4 --> n0100ab5c
  n0100ae6c --> n0100be3c
  n0100ae6c --> n0100de78
  n0100ae6c --> n01027698
  n0100ae6c --> n0001aa40
  n0100af0c --> n0100ae6c
  n0100af0c --> n0001aa40
  n0100af0c --> n00000c3c
  n0100af0c --> n000209b4
  n0100af0c --> n00007c10
  n0100af0c --> n000251f4
  n0100af0c --> n0001caf0
  n0100af0c --> n00017650
  n0100b0b8 --> n0100be3c
  n0100b0b8 --> n0100de78
  n0100b0b8 --> n01027698
  n0100b0b8 --> n0001aa40
  n0100b130 --> n0100b0b8
  n0100b130 --> n0001aa40
  n0100b130 --> n00000c3c
  n0100b130 --> n0000aa04
  n0100b130 --> n0001caf0
  n0100b130 --> n01033e30
  n0100b130 --> n0100c200
  n0100b130 --> n0100e0bc
  n0100b2f0 --> n0000b598
  n0100b2f0 --> n00007c10
  n0100b2f0 --> n000251f4
  n0100b2f0 --> n00009888
  n0100b2f0 --> n0001fb94
  n0100b2f0 --> n00021660
  n0100b2f0 --> n000215ac
  n0100b2f0 --> n00020220
  n0100bf70 --> n0100bf14
  n0100c024 --> n0001aa40
  n0100c200 --> n0103a5ec
  n0100c200 --> n0103aec0
  n0100c200 --> n00000340
  n0100c200 --> n0001aa40
  n0100c200 --> n0100bcc0
  n0100c200 --> n0100c0f8
  n0100c200 --> n0001caf0
  n0100c200 --> n00005a88
  n0100c200 --> n00005a38
  n0100c200 --> n0000ab4c
  n0100c200 --> n00000c3c
  n0100c430 --> n0100be84
  n0100c430 --> n0100bdcc
  n0100c430 --> n01023538
  n0100c430 --> n0001caf0
  n0100c430 --> n0001aa40
  n0100c430 --> n000209b4
  n0100c430 --> n00025924
  n0100c430 --> n00000c3c
  n0100c790 --> n0000aaf8
  n0100c814 --> n0100be3c
  n0100c814 --> n00005a38
  n0100c814 --> n0000ab4c
  n0100c814 --> n00017650
  n0100c858 --> n0000b2ac
  n0100c858 --> n0000af20
  n0100c858 --> n00005a88
  n0100cee0 --> n0100be3c
  n0100cee0 --> n0000b248
  n0100cee0 --> n00020a90
  n0100e0bc --> n0103a5ec
  n0100e0bc --> n0103aec0
  n0100e0bc --> n00000340
  n0100e0bc --> n0001aa40
  n0100e0bc --> n0100dcc0
  n0100e0bc --> n0001caf0
  n0100e0bc --> n00005a88
  n0100e0bc --> n00005a38
  n0100e0bc --> n0000ab4c
  n0100e0bc --> n0000abe8
  n0100e0bc --> n00000c3c
  n0100e29c --> n0100dec0
  n0100e29c --> n0100dd94
  n0100e29c --> n01023538
  n0100e29c --> n0001aa40
  n0100e29c --> n0001caf0
  n0100e29c --> n000209b4
  n0100e29c --> n00025924
  n0100e29c --> n00000c3c
  n0100e798 --> n0100de8c
  n0100ee0c --> n0100de78
  n0100ee0c --> n0000b248
  n0100ee0c --> n00020a90
  n0100ff6c --> n00005b58
  n01024a60 --> n01006760
  n01024a60 --> n00005b58
  n01024a60 --> n0103aff4
  n01024a60 --> n00005a88
  n010309a4 --> n0103096c
  n010309a4 --> n00007c10
  n010309a4 --> n000251f4
  n010309a4 --> n0001caf0
  n010309a4 --> n0000b248
  n010309a4 --> n0001aa40
  n010309a4 --> n010308a8
  n010309a4 --> n01030934
  n010309a4 --> n000209b4
  n01035af0 --> n0001aa40
  n01035af0 --> n01035d00
  n01035af0 --> n00000340
  n01035af0 --> n00005b58
  n01035af0 --> n00005a88
  n01035af0 --> n01007b40
  n01035af0 --> n00000c3c
  n01035af0 --> n00004f78
  n0105233c --> n0002fe30
  n0105233c --> n0002fe4c
  n0105233c --> n0104fb94
  n0105233c --> n0002d1b4
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
