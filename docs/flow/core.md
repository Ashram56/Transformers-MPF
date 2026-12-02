# Game lifecycle

**Visual diagram: [core.svg](core.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


Taken from the decompile by `rom/tools/gen_flow.py` (tag code): 86 nodes, 113 edges, each node one ROM address, each edge a call in the caller body. Blue = named function, grey = unnamed (address only), orange = name inherited from Tron's decompile (inferred, rom/README.md).

```mermaid
flowchart LR
  n00000a84["attract_start\n0x00000a84"]:::named
  n00019c64["game_init\n0x00019c64"]:::named
  n00019d30["ball_start\n0x00019d30"]:::named
  n0001abb4["next_up\n0x0001abb4"]:::named
  n0001db40["tilt\n0x0001db40"]:::named
  n00019874["match_award\n0x00019874"]:::named
  n00018d54["high_score_entry\n0x00018d54"]:::named
  n0001c410["replay_award\n0x0001c410"]:::named
  n0001c5fc["replay_check\n0x0001c5fc"]:::named
  n0001caf0["score_add\n0x0001caf0"]:::named
  n0001b6ec["score_award_check\n0x0001b6ec"]:::named
  n0103b39c["serve_ball\n0x0103b39c"]:::named
  n01039ed4["trough_drain_check\n0x01039ed4"]:::named
  n0103a5ec["balls_in_play\n0x0103a5ec"]:::named
  n00006e50["event_post\n0x00006e50"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n0000b7e4["sub_0000b7e4\n0x0000b7e4"]:::gen
  n00007c10["leff_start\n0x00007c10"]:::named
  n00020a90["sub_00020a90\n0x00020a90"]:::gen
  n00005a38["game_flag_clear\n0x00005a38"]:::named
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n00020be4["deff_stop\n0x00020be4"]:::named
  n00025e6c["sub_00025e6c\n0x00025e6c"]:::gen
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n00005870["sub_00005870\n0x00005870"]:::gen
  n0001ab88["sub_0001ab88\n0x0001ab88"]:::gen
  n00017fdc["sub_00017fdc\n0x00017fdc"]:::gen
  n0001d624["sub_0001d624\n0x0001d624"]:::gen
  n0001aae4["sub_0001aae4\n0x0001aae4"]:::gen
  n00005b58["sub_00005b58\n0x00005b58"]:::gen
  n000074fc["sub_000074fc\n0x000074fc"]:::gen
  n00017d2c["sub_00017d2c\n0x00017d2c"]:::gen
  n0001801c["sub_0001801c\n0x0001801c"]:::gen
  n0001aa40["current_player\n0x0001aa40"]:::named
  n00018284["sub_00018284\n0x00018284"]:::gen
  n0001aacc["sub_0001aacc\n0x0001aacc"]:::gen
  n000043c8["sub_000043c8\n0x000043c8"]:::gen
  n0001a760["sub_0001a760\n0x0001a760"]:::gen
  n00005bb0["sub_00005bb0\n0x00005bb0"]:::gen
  n0001aa74["task_set_id\n0x0001aa74"]:::named
  n0001a7b4["sub_0001a7b4\n0x0001a7b4"]:::gen
  n0001da38["sub_0001da38\n0x0001da38"]:::gen
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n0000d8c4["sub_0000d8c4\n0x0000d8c4"]:::gen
  n00006668["sub_00006668\n0x00006668"]:::gen
  n00003650["sub_00003650\n0x00003650"]:::gen
  n000251f4["snd_play\n0x000251f4"]:::named
  n00004f78["error_log\n0x00004f78"]:::named
  n00000340["adj_get\n0x00000340"]:::named
  n0000f4e0["sub_0000f4e0\n0x0000f4e0"]:::gen
  n000041a0["sub_000041a0\n0x000041a0"]:::gen
  n00019378["sub_00019378\n0x00019378"]:::gen
  n0002fd80["memset\n0x0002fd80"]:::named
  n00018644["sub_00018644\n0x00018644"]:::gen
  n00018ab4["sub_00018ab4\n0x00018ab4"]:::gen
  n0001855c["sub_0001855c\n0x0001855c"]:::gen
  n000185c8["sub_000185c8\n0x000185c8"]:::gen
  n00018b70["sub_00018b70\n0x00018b70"]:::gen
  n0001e994["sub_0001e994\n0x0001e994"]:::gen
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n00018170["sub_00018170\n0x00018170"]:::gen
  n00009ec8["nvram_unlock\n0x00009ec8"]:::named
  n00001cc0["sub_00001cc0\n0x00001cc0"]:::gen
  n0000aa04["task_create\n0x0000aa04"]:::named
  n0001a928["sub_0001a928\n0x0001a928"]:::gen
  n0001a94c["num_players\n0x0001a94c"]:::named
  n0001e194["sub_0001e194\n0x0001e194"]:::gen
  n000183ac["sub_000183ac\n0x000183ac"]:::gen
  n00017d60["sub_00017d60\n0x00017d60"]:::gen
  n000192e8["sub_000192e8\n0x000192e8"]:::gen
  n0001b1f0["sub_0001b1f0\n0x0001b1f0"]:::gen
  n0001b624["sub_0001b624\n0x0001b624"]:::gen
  n0001b534["sub_0001b534\n0x0001b534"]:::gen
  n00017acc["ball_save_arm\n0x00017acc"]:::named
  n0001ce44["sub_0001ce44\n0x0001ce44"]:::gen
  n0000ab4c["sub_0000ab4c\n0x0000ab4c"]:::gen
  n0103a758["sub_0103a758\n0x0103a758"]:::gen
  n0103a4d0["sub_0103a4d0\n0x0103a4d0"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n01037e5c["balls_count_all\n0x01037e5c"]:::named
  n0103a1c4["sub_0103a1c4\n0x0103a1c4"]:::gen
  n0103a228["sub_0103a228\n0x0103a228"]:::gen
  n01037bdc["sub_01037bdc\n0x01037bdc"]:::gen
  n01037c9c["sub_01037c9c\n0x01037c9c"]:::gen
  n0103801c["sub_0103801c\n0x0103801c"]:::gen
  n00017b3c["ball_save_try\n0x00017b3c"]:::named
  n00019c64 --> n00019d30
  n00019d30 --> n0103b39c
  n0001c5fc --> n0001c410
  n0001caf0 --> n0001c5fc
  n0001caf0 --> n0001b6ec
  n01039ed4 --> n0103b39c
  n00000a84 --> n00006e50
  n00000a84 --> n000209b4
  n00000a84 --> n0000b7e4
  n00000a84 --> n00007c10
  n00019c64 --> n00006e50
  n00019c64 --> n00020a90
  n00019c64 --> n00005a38
  n00019c64 --> n00005a88
  n00019c64 --> n00020be4
  n00019c64 --> n00025e6c
  n00019c64 --> n0000ae1c
  n00019c64 --> n00005870
  n00019c64 --> n0001ab88
  n00019c64 --> n00017fdc
  n00019c64 --> n0001d624
  n00019d30 --> n00006e50
  n00019d30 --> n0000ae1c
  n00019d30 --> n0001aae4
  n00019d30 --> n00005b58
  n00019d30 --> n00005870
  n00019d30 --> n000074fc
  n00019d30 --> n00017d2c
  n00019d30 --> n0001801c
  n00019d30 --> n000209b4
  n00019d30 --> n0001aa40
  n00019d30 --> n00007c10
  n0001abb4 --> n00006e50
  n0001abb4 --> n00018284
  n0001abb4 --> n00005a88
  n0001abb4 --> n00005a38
  n0001abb4 --> n0001aa40
  n0001abb4 --> n0001aacc
  n0001abb4 --> n000043c8
  n0001abb4 --> n0001a760
  n0001abb4 --> n00005bb0
  n0001abb4 --> n0001aa74
  n0001abb4 --> n0001a7b4
  n0001db40 --> n0001da38
  n0001db40 --> n00006e50
  n0001db40 --> n00000c3c
  n0001db40 --> n0000d8c4
  n0001db40 --> n00006668
  n0001db40 --> n00003650
  n0001db40 --> n0000ae1c
  n0001db40 --> n00005870
  n0001db40 --> n00025e6c
  n0001db40 --> n000209b4
  n0001db40 --> n00007c10
  n0001db40 --> n000251f4
  n00019874 --> n00004f78
  n00019874 --> n00000340
  n00019874 --> n0000f4e0
  n00019874 --> n000041a0
  n00019874 --> n00019378
  n00019874 --> n00000c3c
  n00018d54 --> n0002fd80
  n00018d54 --> n00018644
  n00018d54 --> n00018ab4
  n00018d54 --> n0001855c
  n00018d54 --> n000185c8
  n00018d54 --> n00018b70
  n00018d54 --> n0001e994
  n00018d54 --> n00006e50
  n00018d54 --> n000209b4
  n00018d54 --> n0000acfc
  n00018d54 --> n00000340
  n0001c410 --> n0001e994
  n0001c410 --> n00000340
  n0001c410 --> n000041a0
  n0001c410 --> n00019378
  n0001c410 --> n0000f4e0
  n0001c410 --> n00018170
  n0001c410 --> n00009ec8
  n0001c410 --> n00001cc0
  n0001c410 --> n00000c3c
  n0001c410 --> n0000aa04
  n0001c5fc --> n0001a928
  n0001caf0 --> n0001aa40
  n0001caf0 --> n0001a928
  n0001caf0 --> n0001a94c
  n0001caf0 --> n00004f78
  n0001caf0 --> n00006e50
  n0001caf0 --> n0001e194
  n0001caf0 --> n00005a38
  n0001caf0 --> n000183ac
  n0001caf0 --> n00017d60
  n0001caf0 --> n000192e8
  n0001b6ec --> n0001b1f0
  n0001b6ec --> n0001a928
  n0001b6ec --> n0001b624
  n0001b6ec --> n0001b534
  n0103b39c --> n00006e50
  n0103b39c --> n00017acc
  n0103b39c --> n0001ce44
  n0103b39c --> n0000ab4c
  n0103b39c --> n0103a758
  n01039ed4 --> n0103a4d0
  n01039ed4 --> n0000b248
  n01039ed4 --> n01037e5c
  n01039ed4 --> n0103a1c4
  n01039ed4 --> n0103a228
  n01039ed4 --> n01037bdc
  n01039ed4 --> n01037c9c
  n01039ed4 --> n0103801c
  n01039ed4 --> n00017b3c
  n0103a5ec --> n0000b248
  n0103a5ec --> n0103a1c4
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
  classDef tron fill:#ffe9b3,stroke:#963
```
