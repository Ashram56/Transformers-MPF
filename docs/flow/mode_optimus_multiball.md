# Mode diagram: optimus_multiball

**Visual diagram: [mode_optimus_multiball.svg](mode_optimus_multiball.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 78 nodes (29 roots = functions containing the addresses cited by `rom/rules/modes/optimus_multiball.md`), 123 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n0002fef0["vsprintf\n0x0002fef0"]:::root
  n01002f0c["combo_shot\n0x01002f0c"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n0100e798["deff_0x2b_when_state_3\n0x0100e798"]:::root
  n01025cf0["optimus_battle_player_reset_at_game_start\n0x01025cf0"]:::root
  n01025d7c["allowed_if_no_modes_01027698_0102970c_0100be3c_0100de78_0100ff6c_0103657c_010260c4\n0x01025d7c"]:::root
  n01025de4["optimus_access_hit\n0x01025de4"]:::root
  n010260d8["optimus_battle_gate\n0x010260d8"]:::root
  n010261cc["optimus_battle_set_hits_needed\n0x010261cc"]:::root
  n01026240["optimus_battle_start_award\n0x01026240"]:::root
  n0102628c["optimus_battle_start\n0x0102628c"]:::root
  n010262f0["optimus_battle_hit\n0x010262f0"]:::root
  n01026418["clear_player_bytes_2111f87_2111f8b_and_2111f7b\n0x01026418"]:::root
  n0102779c["value_150000_100000a_25000b_cap_500000_at_02111fa3\n0x0102779c"]:::root
  n0102781c["double_of_0102779c_cap_1000000\n0x0102781c"]:::root
  n01027874["scaled_value_table_040c72f0_cap_min_1000000\n0x01027874"]:::root
  n01027994["optimus_mb_a_start\n0x01027994"]:::root
  n01027b74["optimus_mb_a_hit\n0x01027b74"]:::root
  n01027ec0["start_task_0x89_arg_00035304_unless_attract\n0x01027ec0"]:::root
  n010285a0["gated_by_task_0x71_deff_0x39_of_01027698\n0x010285a0"]:::root
  n01029810["value_150000_100000a_25000b_cap_500000_at_02111ff3\n0x01029810"]:::root
  n01029890["double_of_01029810_cap_1000000\n0x01029890"]:::root
  n010298e8["scaled_value_table_040c7454_cap_min_1000000\n0x010298e8"]:::root
  n01029a08["optimus_mb_d_start\n0x01029a08"]:::root
  n01029bf4["optimus_mb_d_hit\n0x01029bf4"]:::root
  n01029fa4["start_task_0x8a_arg_0003537c_unless_attract\n0x01029fa4"]:::root
  n0102a6e4["gated_by_task_0x72_deff_0x3f_of_0102970c\n0x0102a6e4"]:::root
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
  n0100de8c["flag_0x29_or_tasks_0xbf_running\n0x0100de8c"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n0100be3c["game_flag_0x25_test\n0x0100be3c"]:::gen
  n000251f4["snd_play\n0x000251f4"]:::named
  n01025ccc["clear_player_byte_2111f7b\n0x01025ccc"]:::gen
  n000209b4["deff_start\n0x000209b4"]:::named
  n010260c4["game_flag_0x46_test\n0x010260c4"]:::gen
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n00004f78["error_log\n0x00004f78"]:::named
  n01026484["optimus_battle_clear\n0x01026484"]:::named
  n01033e30["game_fn_01033e30\n0x01033e30"]:::named
  n0103a5ec["balls_in_play\n0x0103a5ec"]:::named
  n0103aec0["multiball_start\n0x0103aec0"]:::named
  n01027510["shot_mask_state_init_group_1fc0\n0x01027510"]:::gen
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n01025028["game_flag_set_0x49\n0x01025028"]:::gen
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n010276e0["flag_0x1f_or_tasks_0xb7_to_0xb8_running\n0x010276e0"]:::gen
  n01027628["record_accessor_0c729c_x7\n0x01027628"]:::gen
  n00025924["snd_call_sample_count\n0x00025924"]:::named
  n0000aaf8["task_create_if_not_running\n0x0000aaf8"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n01029558["shot_mask_state_init_group_2010\n0x01029558"]:::gen
  n01029754["flag_0x22_or_tasks_0xb9_0xba_running\n0x01029754"]:::gen
  n01029670["record_accessor_0c7400_x7\n0x01029670"]:::gen
  n01035d00["wizard_requirements_done_count\n0x01035d00"]:::gen
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n01007b40["start_task_0x5f_when_000180c8\n0x01007b40"]:::gen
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
  n0100e798 --> n0100de8c
  n01025cf0 --> n0001aa40
  n01025cf0 --> n00000340
  n01025cf0 --> n01026418
  n01025d7c --> n01027698
  n01025d7c --> n0102970c
  n01025d7c --> n0100be3c
  n01025de4 --> n01025d7c
  n01025de4 --> n00007c10
  n01025de4 --> n000251f4
  n01025de4 --> n0001caf0
  n01025de4 --> n0001aa40
  n01025de4 --> n0102628c
  n01025de4 --> n01025ccc
  n01025de4 --> n000209b4
  n010260d8 --> n01027698
  n010260d8 --> n0102970c
  n010260d8 --> n0100be3c
  n010261cc --> n0001aa40
  n01026240 --> n0001aa40
  n0102628c --> n010260c4
  n0102628c --> n00005a88
  n0102628c --> n010261cc
  n0102628c --> n00000c3c
  n0102628c --> n0001caf0
  n0102628c --> n000209b4
  n0102628c --> n00017650
  n0102628c --> n00004f78
  n010262f0 --> n010260d8
  n010262f0 --> n0001aa40
  n010262f0 --> n01026240
  n010262f0 --> n0001caf0
  n010262f0 --> n01026484
  n010262f0 --> n01033e30
  n010262f0 --> n01023538
  n010262f0 --> n01027994
  n010262f0 --> n01029a08
  n010262f0 --> n000209b4
  n010262f0 --> n00007c10
  n010262f0 --> n000251f4
  n01026418 --> n0001aa40
  n01026418 --> n01025ccc
  n0102779c --> n0001aa40
  n0102781c --> n0102779c
  n01027874 --> n0001aa40
  n01027994 --> n0103a5ec
  n01027994 --> n0103aec0
  n01027994 --> n00000340
  n01027994 --> n0001aa40
  n01027994 --> n01027510
  n01027994 --> n0001caf0
  n01027994 --> n01006704
  n01027994 --> n00005a38
  n01027994 --> n00005a88
  n01027994 --> n01025028
  n01027994 --> n0000ab4c
  n01027994 --> n00000c3c
  n01027b74 --> n010276e0
  n01027b74 --> n01027628
  n01027b74 --> n01023538
  n01027b74 --> n0001aa40
  n01027b74 --> n0001caf0
  n01027b74 --> n000209b4
  n01027b74 --> n00025924
  n01027b74 --> n00000c3c
  n01027ec0 --> n0000aaf8
  n010285a0 --> n01027698
  n010285a0 --> n0000b248
  n010285a0 --> n00020a90
  n01029810 --> n0001aa40
  n01029890 --> n01029810
  n010298e8 --> n0001aa40
  n01029a08 --> n0103a5ec
  n01029a08 --> n0103aec0
  n01029a08 --> n00000340
  n01029a08 --> n0001aa40
  n01029a08 --> n01029558
  n01029a08 --> n0001caf0
  n01029a08 --> n01006704
  n01029a08 --> n00005a38
  n01029a08 --> n00005a88
  n01029a08 --> n01025028
  n01029a08 --> n0000ab4c
  n01029a08 --> n00000c3c
  n01029bf4 --> n01029754
  n01029bf4 --> n01029670
  n01029bf4 --> n01023538
  n01029bf4 --> n0001aa40
  n01029bf4 --> n0001caf0
  n01029bf4 --> n000209b4
  n01029bf4 --> n00025924
  n01029bf4 --> n00000c3c
  n01029fa4 --> n0000aaf8
  n0102a6e4 --> n0102970c
  n0102a6e4 --> n0000b248
  n0102a6e4 --> n00020a90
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
