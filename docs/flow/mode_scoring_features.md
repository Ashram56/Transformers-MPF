# Mode diagram: scoring_features

From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 135 nodes (54 roots = functions containing the addresses cited by `rom/rules/modes/scoring_features.md`), 263 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n0001cce0["set_player_index_checked\n0x0001cce0"]:::root
  n010017fc["side_byte_from_choice_word\n0x010017fc"]:::root
  n01001a70["bumblebee_letter_hit\n0x01001a70"]:::root
  n010038b0["task_0xc3_running\n0x010038b0"]:::root
  n010038dc["sub_010038dc\n0x010038dc"]:::root
  n010039a0["double_scoring_start\n0x010039a0"]:::root
  n01003a64["sounds_0x27c_0x27d_when_010038c4\n0x01003a64"]:::root
  n01003a8c["sub_01003a8c\n0x01003a8c"]:::root
  n01004080["store_disabled_switch_mask_01004080\n0x01004080"]:::root
  n0100414c["tasks_0xac_0xae_end_return_1_b\n0x0100414c"]:::root
  n0100415c["tasks_0xac_0xae_end_return_1_a\n0x0100415c"]:::root
  n01004220["sub_01004220\n0x01004220"]:::root
  n01004394["fast_scoring_start\n0x01004394"]:::root
  n01004520["sub_01004520\n0x01004520"]:::root
  n0100457c["sub_0100457c\n0x0100457c"]:::root
  n01004618["task_0xac_running\n0x01004618"]:::root
  n01004644["sub_01004644\n0x01004644"]:::root
  n010047b8["fast_scoring_switch_hook\n0x010047b8"]:::root
  n01004950["sub_01004950\n0x01004950"]:::root
  n010049a8["tasks_0xac_0xae_end_when_0100462c\n0x010049a8"]:::root
  n01006704["any_multiball_running\n0x01006704"]:::root
  n010067bc["any_timed_mode_running\n0x010067bc"]:::root
  n0100683c["timers_paused\n0x0100683c"]:::root
  n0100ff6c["game_flag_0x3c_test\n0x0100ff6c"]:::root
  n0102c56c["pop_value_grow\n0x0102c56c"]:::root
  n0102c624["pops_grow\n0x0102c624"]:::root
  n0102c804["sub_0102c804\n0x0102c804"]:::root
  n0102c878["sub_0102c878\n0x0102c878"]:::root
  n0102c8c8["pop_award\n0x0102c8c8"]:::root
  n0102ca30["pop_task\n0x0102ca30"]:::root
  n0102ca98["sub_0102ca98\n0x0102ca98"]:::root
  n0102d138["leff_029\n0x0102d138"]:::root
  n0102d244["super_pops_level_reset\n0x0102d244"]:::root
  n0102d270["super_pops_value\n0x0102d270"]:::root
  n0102d2bc["super_pops_hits\n0x0102d2bc"]:::root
  n0102d31c["super_pops_light\n0x0102d31c"]:::root
  n0102e88c["fast_scoring_set_hits_needed\n0x0102e88c"]:::root
  n0102e994["no_multiball_no_timed_mode\n0x0102e994"]:::root
  n0102e9c0["twobank_hit\n0x0102e9c0"]:::root
  n010320a4["sub_010320a4\n0x010320a4"]:::root
  n01032294["sub_01032294\n0x01032294"]:::root
  n01032344["deff_145_right_spinner\n0x01032344"]:::root
  n01032460["leff_152\n0x01032460"]:::root
  n010324dc["player_byte_02112103_clear_flag_4c\n0x010324dc"]:::root
  n01032510["mode_value_from_byte_02112103\n0x01032510"]:::root
  n0103255c["mode_hits_from_byte_02112103\n0x0103255c"]:::root
  n010325bc["sub_010325bc\n0x010325bc"]:::root
  n01032f8c["sub_01032f8c\n0x01032f8c"]:::root
  n01033488["sub_01033488\n0x01033488"]:::root
  n01033a08["sub_01033a08\n0x01033a08"]:::root
  n01033adc["sub_01033adc\n0x01033adc"]:::root
  n01033c00["sub_01033c00\n0x01033c00"]:::root
  n01033c40["sub_01033c40\n0x01033c40"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n00004f78["error_log\n0x00004f78"]:::named
  n0001aa40["current_player\n0x0001aa40"]:::named
  n010018b4["sub_010018b4\n0x010018b4"]:::gen
  n0001caf0["score_add\n0x0001caf0"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n0000b248["task_running\n0x0000b248"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n0000b4b0["task_set_id\n0x0000b4b0"]:::gen
  n00017650["request_music_refresh\n0x00017650"]:::gen
  n00004ef4["default\n0x00004ef4"]:::named
  n0000b2ac["task_running_range\n0x0000b2ac"]:::named
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n00000340["adj_get\n0x00000340"]:::named
  n0000ab4c["task_create_replace\n0x0000ab4c"]:::gen
  n0000b598["sub_0000b598\n0x0000b598"]:::gen
  n00007c10["leff_start\n0x00007c10"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n010038c4["tasks_0xc3_to_0xc4_running\n0x010038c4"]:::gen
  n00024ac8["snd_handle_next\n0x00024ac8"]:::gen
  n00025044["snd_resolve_call\n0x00025044"]:::named
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n0000d480["sw_is_disabled\n0x0000d480"]:::named
  n01006878["wait_display_idle\n0x01006878"]:::named
  n0000ba94["random_below\n0x0000ba94"]:::named
  n01004a34["sub_01004a34\n0x01004a34"]:::gen
  n0100462c["tasks_0xac_to_0xae_running\n0x0100462c"]:::gen
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n0103070c["coil_8_pulse_by_level\n0x0103070c"]:::gen
  n01004050["record_accessor_0c5da0_x3\n0x01004050"]:::gen
  n0000aa04["task_create\n0x0000aa04"]:::named
  n0000aaf8["task_create_if_not_running\n0x0000aaf8"]:::gen
  n01019058["game_flag_0x1e_test\n0x01019058"]:::gen
  n01027698["game_flag_0x1f_test\n0x01027698"]:::gen
  n0102970c["game_flag_0x22_test\n0x0102970c"]:::gen
  n01017780["task_0x9c_running\n0x01017780"]:::gen
  n0101e2c8["task_0x9e_running\n0x0101e2c8"]:::gen
  n0101c8a4["task_0xa0_running\n0x0101c8a4"]:::gen
  n0000d8ac["sub_0000d8ac\n0x0000d8ac"]:::gen
  n01006634["tasks_0x5d_to_0x7e_running\n0x01006634"]:::gen
  n00005b58["game_flag_test\n0x00005b58"]:::gen
  n01033e30["player_side\n0x01033e30"]:::named
  n0001a928["player_number_checked\n0x0001a928"]:::gen
  n0001a94c["num_players\n0x0001a94c"]:::named
  n00006e50["event_post\n0x00006e50"]:::named
  n0001c5fc["replay_check\n0x0001c5fc"]:::named
  n0001b6ec["score_award_check\n0x0001b6ec"]:::named
  n0102c8b8["sub_0102c8b8\n0x0102c8b8"]:::gen
  n0000b780["sub_0000b780\n0x0000b780"]:::gen
  n0000b7e4["effect_tasks_kill_by_id\n0x0000b7e4"]:::gen
  n00007f1c["sub_00007f1c\n0x00007f1c"]:::gen
  n00007200["lamp_layer_alloc\n0x00007200"]:::gen
  n00007814["lamp_set_bit\n0x00007814"]:::gen
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n01032094["sub_01032094\n0x01032094"]:::gen
  n00025924["snd_call_sample_count\n0x00025924"]:::named
  n00025250["sub_00025250\n0x00025250"]:::gen
  n01032090["sub_01032090\n0x01032090"]:::gen
  n0001ffd4["dmd_page_alloc\n0x0001ffd4"]:::named
  n0001fb78["dmd_clear_bg_page\n0x0001fb78"]:::gen
  n000215ac["text_draw_msg_page\n0x000215ac"]:::named
  n00021660["text_printf_msg\n0x00021660"]:::named
  n010302ec["deff_status_frames\n0x010302ec"]:::named
  n0103058c["sub_0103058c\n0x0103058c"]:::gen
  n000081f4["sub_000081f4\n0x000081f4"]:::gen
  n00005fd4["coilgroup_pulse\n0x00005fd4"]:::named
  n00001bdc["sum8_bytes\n0x00001bdc"]:::gen
  n0000b648["sub_0000b648\n0x0000b648"]:::gen
  n00000ad0["sub_00000ad0\n0x00000ad0"]:::gen
  n00009ec8["nvram_unlock\n0x00009ec8"]:::named
  n00005350["sub_00005350\n0x00005350"]:::gen
  n010062f0["pause_timers\n0x010062f0"]:::gen
  n010237ac["deff_0x32_for_award_record\n0x010237ac"]:::gen
  n010365c4["wizard_mb_hit\n0x010365c4"]:::gen
  n01010174["wizard_side_mode_hit\n0x01010174"]:::gen
  n01022cf8["battle_lit_advance\n0x01022cf8"]:::gen
  n0002fe30["strcpy\n0x0002fe30"]:::named
  n0002fe4c["strlen\n0x0002fe4c"]:::named
  n0104fb94["hex_digit_value\n0x0104fb94"]:::gen
  n0002d1b4["udiv32\n0x0002d1b4"]:::gen
  n0001cce0 --> n00004f78
  n010017fc --> n0001aa40
  n01001a70 --> n010018b4
  n01001a70 --> n0001aa40
  n01001a70 --> n0001caf0
  n01001a70 --> n000209b4
  n01001a70 --> n010039a0
  n01001a70 --> n010017fc
  n010038b0 --> n0000b248
  n010038dc --> n0100683c
  n010038dc --> n0000acfc
  n010038dc --> n000251f4
  n010038dc --> n0000b4b0
  n010038dc --> n00017650
  n010038dc --> n00004ef4
  n010039a0 --> n0000b2ac
  n010039a0 --> n0000af20
  n010039a0 --> n00000340
  n010039a0 --> n0000ab4c
  n010039a0 --> n0001cce0
  n010039a0 --> n0000b598
  n010039a0 --> n000209b4
  n010039a0 --> n00007c10
  n010039a0 --> n00000c3c
  n010039a0 --> n00005a38
  n01003a64 --> n010038c4
  n01003a64 --> n000251f4
  n01003a64 --> n00024ac8
  n01003a64 --> n00025044
  n01003a8c --> n010038c4
  n01003a8c --> n00000340
  n01003a8c --> n0000ae1c
  n01003a8c --> n0000ab4c
  n01003a8c --> n0001cce0
  n01004080 --> n0000d480
  n0100414c --> n010049a8
  n0100415c --> n010049a8
  n01004220 --> n01006878
  n01004220 --> n0100683c
  n01004220 --> n0000acfc
  n01004220 --> n0000b4b0
  n01004220 --> n00017650
  n01004394 --> n0000b2ac
  n01004394 --> n0000af20
  n01004394 --> n00000340
  n01004394 --> n0001caf0
  n01004394 --> n0000ab4c
  n01004394 --> n01004080
  n01004394 --> n0000ba94
  n01004394 --> n0001aa40
  n01004394 --> n00005a38
  n01004394 --> n00000c3c
  n01004394 --> n01004a34
  n01004520 --> n01004618
  n01004520 --> n000209b4
  n0100457c --> n0100462c
  n0100457c --> n00000340
  n0100457c --> n0000ae1c
  n0100457c --> n0000ab4c
  n0100457c --> n000209b4
  n0100457c --> n00017650
  n01004618 --> n0000b248
  n01004644 --> n0001caf0
  n01004644 --> n0001aa40
  n01004644 --> n00020a90
  n01004644 --> n0000b248
  n01004644 --> n01006704
  n01004644 --> n000209b4
  n01004644 --> n000251f4
  n01004644 --> n00007c10
  n01004644 --> n00000340
  n01004644 --> n0103070c
  n010047b8 --> n0100462c
  n010047b8 --> n01004050
  n010047b8 --> n01004080
  n010047b8 --> n0001aa40
  n010047b8 --> n00007c10
  n010047b8 --> n0000b248
  n010047b8 --> n0000aa04
  n01004950 --> n0000aaf8
  n010049a8 --> n0100462c
  n010049a8 --> n0000af20
  n010049a8 --> n01004950
  n01006704 --> n01019058
  n01006704 --> n01027698
  n01006704 --> n0102970c
  n010067bc --> n01017780
  n010067bc --> n0101e2c8
  n010067bc --> n0101c8a4
  n0100683c --> n0000d8ac
  n0100683c --> n01006634
  n0100683c --> n0000b248
  n0100ff6c --> n00005b58
  n0102c56c --> n0001aa40
  n0102c624 --> n0102c56c
  n0102c624 --> n0001aa40
  n0102c624 --> n0001caf0
  n0102c624 --> n00000c3c
  n0102c624 --> n000209b4
  n0102c804 --> n010038b0
  n0102c804 --> n01004618
  n0102c804 --> n01033e30
  n0102c804 --> n000251f4
  n0102c804 --> n0001aa40
  n0102c804 --> n0001a928
  n0102c804 --> n0001a94c
  n0102c804 --> n00004f78
  n0102c804 --> n00006e50
  n0102c804 --> n0001c5fc
  n0102c804 --> n0001b6ec
  n0102c804 --> n00005a38
  n0102c878 --> n01006704
  n0102c878 --> n0100ff6c
  n0102c8c8 --> n0102c8b8
  n0102c8c8 --> n0001aa40
  n0102c8c8 --> n0001caf0
  n0102c8c8 --> n000209b4
  n0102c8c8 --> n00005a38
  n0102c8c8 --> n00020a90
  n0102c8c8 --> n00007c10
  n0102c8c8 --> n000251f4
  n0102c8c8 --> n0102c878
  n0102c8c8 --> n01033e30
  n0102c8c8 --> n0001a94c
  n0102c8c8 --> n00004f78
  n0102c8c8 --> n00006e50
  n0102c8c8 --> n0001c5fc
  n0102c8c8 --> n0001b6ec
  n0102ca30 --> n0102c8c8
  n0102ca30 --> n0000acfc
  n0102ca98 --> n0000b248
  n0102ca98 --> n0102c8c8
  n0102ca98 --> n0000aa04
  n0102ca98 --> n00007c10
  n0102ca98 --> n0000b780
  n0102ca98 --> n0000b7e4
  n0102d138 --> n00007f1c
  n0102d138 --> n00007200
  n0102d138 --> n00007814
  n0102d138 --> n0000acfc
  n0102d138 --> n00004ef4
  n0102d244 --> n0001aa40
  n0102d270 --> n0001aa40
  n0102d2bc --> n0001aa40
  n0102d31c --> n0102d270
  n0102d31c --> n0001aa40
  n0102d31c --> n0102d2bc
  n0102d31c --> n00005a88
  n0102d31c --> n0000aa04
  n0102d31c --> n00000c3c
  n0102e88c --> n0001aa40
  n0102e994 --> n01006704
  n0102e994 --> n010067bc
  n0102e9c0 --> n0102e994
  n0102e9c0 --> n00007c10
  n0102e9c0 --> n000251f4
  n0102e9c0 --> n0001caf0
  n0102e9c0 --> n0000b248
  n0102e9c0 --> n0001aa40
  n0102e9c0 --> n01004394
  n0102e9c0 --> n0102e88c
  n0102e9c0 --> n000209b4
  n010320a4 --> n01032094
  n010320a4 --> n0001aa40
  n010320a4 --> n0001caf0
  n010320a4 --> n000209b4
  n010320a4 --> n00005a38
  n010320a4 --> n00020a90
  n010320a4 --> n00007c10
  n010320a4 --> n000251f4
  n010320a4 --> n00025924
  n010320a4 --> n00025250
  n01032294 --> n0000b248
  n01032294 --> n010320a4
  n01032294 --> n0000aa04
  n01032294 --> n0000d480
  n01032294 --> n01033488
  n01032294 --> n01032090
  n01032294 --> n0000ae1c
  n01032344 --> n0001ffd4
  n01032344 --> n0001fb78
  n01032344 --> n000215ac
  n01032344 --> n00021660
  n01032344 --> n010302ec
  n01032344 --> n0103058c
  n01032460 --> n000081f4
  n01032460 --> n00005fd4
  n01032460 --> n00001bdc
  n01032460 --> n0000b648
  n01032460 --> n00004ef4
  n010324dc --> n0001aa40
  n010324dc --> n00005a38
  n01032510 --> n0001aa40
  n0103255c --> n0001aa40
  n010325bc --> n01032510
  n010325bc --> n0001aa40
  n010325bc --> n0103255c
  n010325bc --> n00005a88
  n010325bc --> n0000aa04
  n010325bc --> n00000ad0
  n010325bc --> n00009ec8
  n01032f8c --> n00005350
  n01032f8c --> n0000aaf8
  n01032f8c --> n0000b248
  n01032f8c --> n010062f0
  n01032f8c --> n00006e50
  n01032f8c --> n00000c3c
  n01033488 --> n00000c3c
  n01033488 --> n010237ac
  n01033488 --> n010365c4
  n01033488 --> n01010174
  n01033488 --> n0001aa40
  n01033488 --> n0001caf0
  n01033488 --> n00007c10
  n01033488 --> n0000af20
  n01033488 --> n0000aa04
  n01033a08 --> n01032294
  n01033a08 --> n010047b8
  n01033a08 --> n01003a64
  n01033a08 --> n0001aa40
  n01033a08 --> n0001a94c
  n01033a08 --> n00004f78
  n01033a08 --> n00006e50
  n01033a08 --> n0001c5fc
  n01033a08 --> n0001b6ec
  n01033a08 --> n00005a38
  n01033adc --> n00000c3c
  n01033adc --> n01022cf8
  n01033adc --> n010047b8
  n01033adc --> n01003a64
  n01033adc --> n0001aa40
  n01033adc --> n0001a94c
  n01033adc --> n00004f78
  n01033adc --> n00006e50
  n01033adc --> n0001c5fc
  n01033adc --> n0001b6ec
  n01033adc --> n00005a38
  n01033c00 --> n00000c3c
  n01033c00 --> n010047b8
  n01033c00 --> n01003a64
  n01033c00 --> n0102e9c0
  n01033c00 --> n0001aa40
  n01033c00 --> n0001a94c
  n01033c00 --> n00004f78
  n01033c00 --> n00006e50
  n01033c00 --> n0001c5fc
  n01033c00 --> n0001b6ec
  n01033c00 --> n00005a38
  n01033c40 --> n00000c3c
  n01033c40 --> n010047b8
  n01033c40 --> n01003a64
  n01033c40 --> n0102e9c0
  n01033c40 --> n0001aa40
  n01033c40 --> n0001a94c
  n01033c40 --> n00004f78
  n01033c40 --> n00006e50
  n01033c40 --> n0001c5fc
  n01033c40 --> n0001b6ec
  n01033c40 --> n00005a38
  n0105233c --> n0002fe30
  n0105233c --> n0002fe4c
  n0105233c --> n0104fb94
  n0105233c --> n0002d1b4
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
