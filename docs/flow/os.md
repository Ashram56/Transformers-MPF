# OS: tasks, events, switches, settings

**Visual diagram: [os.svg](os.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


Taken from the decompile by `rom/tools/gen_flow.py` (tag code): 37 nodes, 35 edges, each node one ROM address, each edge a call in the caller body. Blue = named function, grey = unnamed (address only), orange = name inherited from Tron's decompile (inferred, rom/README.md).

```mermaid
flowchart LR
  n0000aa04["task_create\n0x0000aa04"]:::named
  n0000acfc["task_sleep\n0x0000acfc"]:::named
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n00006e50["event_post\n0x00006e50"]:::named
  n00006da8["event_hook_add\n0x00006da8"]:::named
  n0000dc44["switch_dispatch_debounce\n0x0000dc44"]:::named
  n00000340["adj_get\n0x00000340"]:::named
  n00000c3c["audit_add\n0x00000c3c"]:::named
  n00009ec8["nvram_unlock\n0x00009ec8"]:::named
  n0000ba94["random_below\n0x0000ba94"]:::named
  n0000bae8["bag_weighted_pick\n0x0000bae8"]:::named
  n00004f78["error_log\n0x00004f78"]:::named
  n0000a4d0["sub_0000a4d0\n0x0000a4d0"]:::gen
  n0002fd80["memset\n0x0002fd80"]:::named
  n0000a794["sub_0000a794\n0x0000a794"]:::gen
  n00001bdc["sub_00001bdc\n0x00001bdc"]:::gen
  n0000b648["sub_0000b648\n0x0000b648"]:::gen
  n0002bdb8["sub_0002bdb8\n0x0002bdb8"]:::gen
  n0002bd48["sub_0002bd48\n0x0002bd48"]:::gen
  n00014f1c["sub_00014f1c\n0x00014f1c"]:::gen
  n00004ef4["default\n0x00004ef4"]:::named
  n000001d8["sub_000001d8\n0x000001d8"]:::gen
  n0000ad64["sub_0000ad64\n0x0000ad64"]:::gen
  n0000a9bc["sub_0000a9bc\n0x0000a9bc"]:::gen
  n00004f58["fatal_halt\n0x00004f58"]:::named
  n0002fb1c["sub_0002fb1c\n0x0002fb1c"]:::gen
  n0000d2d4["sub_0000d2d4\n0x0000d2d4"]:::gen
  n0000d700["sub_0000d700\n0x0000d700"]:::gen
  n000003d8["sub_000003d8\n0x000003d8"]:::gen
  n0001436c["sub_0001436c\n0x0001436c"]:::gen
  n00000ad0["sub_00000ad0\n0x00000ad0"]:::gen
  n00001c50["sub_00001c50\n0x00001c50"]:::gen
  n0001485c["sub_0001485c\n0x0001485c"]:::gen
  n00009f3c["sub_00009f3c\n0x00009f3c"]:::gen
  n0000ba64["sub_0000ba64\n0x0000ba64"]:::gen
  n0000e374["sub_0000e374\n0x0000e374"]:::gen
  n0000e3a0["sub_0000e3a0\n0x0000e3a0"]:::gen
  n0000dc44 --> n0000aa04
  n0000dc44 --> n00006e50
  n00000c3c --> n00009ec8
  n0000bae8 --> n0000ba94
  n0000aa04 --> n00004f78
  n0000aa04 --> n0000a4d0
  n0000aa04 --> n0002fd80
  n0000aa04 --> n0000a794
  n0000acfc --> n00001bdc
  n0000acfc --> n0000b648
  n0000acfc --> n0002bdb8
  n0000acfc --> n0002bd48
  n0000acfc --> n00014f1c
  n0000acfc --> n00004ef4
  n0000acfc --> n000001d8
  n0000ae1c --> n0000ad64
  n0000ae1c --> n0000a9bc
  n00006e50 --> n00004f58
  n00006da8 --> n0002fb1c
  n00006da8 --> n00004f58
  n0000dc44 --> n0000d2d4
  n0000dc44 --> n0000d700
  n00000340 --> n00004f78
  n00000340 --> n00001bdc
  n00000340 --> n000003d8
  n00000c3c --> n00004f78
  n00000c3c --> n0001436c
  n00000c3c --> n00000ad0
  n00000c3c --> n0002fd80
  n00000c3c --> n00001c50
  n00000c3c --> n0001485c
  n00000c3c --> n00009f3c
  n0000ba94 --> n0000ba64
  n0000bae8 --> n0000e374
  n0000bae8 --> n0000e3a0
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
  classDef tron fill:#ffe9b3,stroke:#963
```
