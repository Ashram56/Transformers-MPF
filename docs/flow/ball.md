# Ball handling, ball save, multiball, ball search

**Visual diagram: [ball.svg](ball.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


Taken from the decompile by `rom/tools/gen_flow.py` (tag code): 47 nodes, 64 edges, each node one ROM address, each edge a call in the caller body. Blue = named function, grey = unnamed (address only), orange = name inherited from Tron's decompile (inferred, rom/README.md).

```mermaid
flowchart LR
  n0103b39c["serve_ball\n0x0103b39c"]:::named
  n01039ed4["trough_drain_check\n0x01039ed4"]:::named
  n00017acc["ball_save_arm\n0x00017acc"]:::named
  n00017b3c["ball_save_try\n0x00017b3c"]:::named
  n00017a28["ball_save_task\n0x00017a28"]:::named
  n0103aec0["multiball_start\n0x0103aec0"]:::named
  n0103a5ec["balls_in_play\n0x0103a5ec"]:::named
  n01037e5c["balls_count_all\n0x01037e5c"]:::named
  n0103b8e0["ball_search_start\n0x0103b8e0"]:::named
  n0103b5e4["task_ball_search\n0x0103b5e4"]:::named
  n00006e50["event_post\n0x00006e50"]:::named
  n0001ce44["sub_0001ce44\n0x0001ce44"]:::gen
  n0000ab4c["sub_0000ab4c\n0x0000ab4c"]:::gen
  n0103a758["sub_0103a758\n0x0103a758"]:::gen
  n0103a4d0["sub_0103a4d0\n0x0103a4d0"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n0103a1c4["sub_0103a1c4\n0x0103a1c4"]:::gen
  n0103a228["sub_0103a228\n0x0103a228"]:::gen
  n01037bdc["sub_01037bdc\n0x01037bdc"]:::gen
  n01037c9c["sub_01037c9c\n0x01037c9c"]:::gen
  n0103801c["sub_0103801c\n0x0103801c"]:::gen
  n00000340["adj_get\n0x00000340"]:::named
  n0000af20["task_kill_range\n0x0000af20"]:::named
  n0000abe8["sub_0000abe8\n0x0000abe8"]:::gen
  n00017b24["sub_00017b24\n0x00017b24"]:::gen
  n0103b4ac["sub_0103b4ac\n0x0103b4ac"]:::gen
  n00017be4["sub_00017be4\n0x00017be4"]:::gen
  n000209b4["deff_start\n0x000209b4"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n000179dc["sub_000179dc\n0x000179dc"]:::gen
  n0000b4b0["sub_0000b4b0\n0x0000b4b0"]:::gen
  n0000b7e4["sub_0000b7e4\n0x0000b7e4"]:::gen
  n0103a188["sub_0103a188\n0x0103a188"]:::gen
  n0000b598["sub_0000b598\n0x0000b598"]:::gen
  n00004f78["error_log\n0x00004f78"]:::named
  n01037c38["balldev_count_switches\n0x01037c38"]:::named
  n0103a40c["sub_0103a40c\n0x0103a40c"]:::gen
  n0103a120["sub_0103a120\n0x0103a120"]:::gen
  n01039de0["sub_01039de0\n0x01039de0"]:::gen
  n00009ec8["nvram_unlock\n0x00009ec8"]:::named
  n000025e8["sub_000025e8\n0x000025e8"]:::gen
  n00006778["sub_00006778\n0x00006778"]:::gen
  n00002afc["sub_00002afc\n0x00002afc"]:::gen
  n00005a88["game_flag_set\n0x00005a88"]:::named
  n00020be4["deff_stop\n0x00020be4"]:::named
  n0103b39c --> n00017acc
  n01039ed4 --> n01037e5c
  n01039ed4 --> n00017b3c
  n01039ed4 --> n0103b39c
  n0103b8e0 --> n0103a5ec
  n0103b5e4 --> n01037e5c
  n0103b39c --> n00006e50
  n0103b39c --> n0001ce44
  n0103b39c --> n0000ab4c
  n0103b39c --> n0103a758
  n01039ed4 --> n0103a4d0
  n01039ed4 --> n0000b248
  n01039ed4 --> n0103a1c4
  n01039ed4 --> n0103a228
  n01039ed4 --> n01037bdc
  n01039ed4 --> n01037c9c
  n01039ed4 --> n0103801c
  n00017acc --> n00000340
  n00017acc --> n0000ab4c
  n00017b3c --> n0000af20
  n00017b3c --> n0000abe8
  n00017b3c --> n00017b24
  n00017b3c --> n0103b4ac
  n00017b3c --> n00017be4
  n00017b3c --> n000209b4
  n00017b3c --> n00007c10
  n00017b3c --> n00000c3c
  n00017a28 --> n00007c10
  n00017a28 --> n0000acfc
  n00017a28 --> n000179dc
  n00017a28 --> n0000b4b0
  n00017a28 --> n0000b7e4
  n0103aec0 --> n0103a188
  n0103aec0 --> n0000ab4c
  n0103aec0 --> n00017be4
  n0103aec0 --> n0000b598
  n0103aec0 --> n0000b7e4
  n0103a5ec --> n0000b248
  n0103a5ec --> n0103a1c4
  n01037e5c --> n0103a4d0
  n01037e5c --> n00004f78
  n01037e5c --> n01037c38
  n0103b8e0 --> n00000340
  n0103b8e0 --> n0103a1c4
  n0103b8e0 --> n0103a228
  n0103b8e0 --> n0103a40c
  n0103b8e0 --> n0103a120
  n0103b8e0 --> n0103801c
  n0103b8e0 --> n01039de0
  n0103b8e0 --> n000209b4
  n0103b8e0 --> n00009ec8
  n0103b5e4 --> n0103a4d0
  n0103b5e4 --> n0000acfc
  n0103b5e4 --> n0103a188
  n0103b5e4 --> n0103a1c4
  n0103b5e4 --> n00006e50
  n0103b5e4 --> n000209b4
  n0103b5e4 --> n00000c3c
  n0103b5e4 --> n000025e8
  n0103b5e4 --> n00006778
  n0103b5e4 --> n00002afc
  n0103b5e4 --> n0000b248
  n0103b5e4 --> n00005a88
  n0103b5e4 --> n00020be4
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
  classDef tron fill:#ffe9b3,stroke:#963
```
