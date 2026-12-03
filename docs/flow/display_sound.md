# Display and sound entry points

**Visual diagram: [display_sound.svg](display_sound.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


Taken from the decompile by `rom/tools/gen_flow.py` (tag code): 39 nodes, 50 edges, each node one ROM address, each edge a call in the caller body. Blue = named function, grey = unnamed (address only), orange = name inherited from Tron's decompile (inferred, rom/README.md).

```mermaid
flowchart LR
  n000201bc["dmd_flip\n0x000201bc"]:::named
  n00020134["dmd_show_pages\n0x00020134"]:::named
  n000200a0["dmd_page_alloc_pair\n0x000200a0"]:::named
  n000215ac["text_draw_msg_page\n0x000215ac"]:::named
  n00021878["text_draw_str\n0x00021878"]:::named
  n00023d28["bitmap_draw\n0x00023d28"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n00020498["deff_start_core\n0x00020498"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n00024ae4["snd_start_sample\n0x00024ae4"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n000073cc["lamp_compositor_tick\n0x000073cc"]:::named
  n00005e20["coil_pulse\n0x00005e20"]:::named
  n00004f78["error_log\n0x00004f78"]:::named
  n0001ffd4["dmd_page_alloc\n0x0001ffd4"]:::named
  n000099f0["msg_get\n0x000099f0"]:::named
  n00021378["text_width\n0x00021378"]:::named
  n00011274["sub_00011274\n0x00011274"]:::gen
  n000112a0["sub_000112a0\n0x000112a0"]:::gen
  n00023a98["bitmap_blit_masked\n0x00023a98"]:::named
  n00023ba4["bitmap_blit\n0x00023ba4"]:::named
  n0000ae1c["task_kill\n0x0000ae1c"]:::named
  n00004f58["fatal_halt\n0x00004f58"]:::named
  n00020478["sub_00020478\n0x00020478"]:::gen
  n0002fd80["memset\n0x0002fd80"]:::named
  n0000aa04["task_create\n0x0000aa04"]:::named
  n00006e50["event_post\n0x00006e50"]:::named
  n00024ac8["sub_00024ac8\n0x00024ac8"]:::gen
  n00025044["snd_resolve_call\n0x00025044"]:::named
  n00009818["sub_00009818\n0x00009818"]:::gen
  n00025c3c["sub_00025c3c\n0x00025c3c"]:::gen
  n00024080["sub_00024080\n0x00024080"]:::gen
  n00009570["sub_00009570\n0x00009570"]:::gen
  n0000611c["sub_0000611c\n0x0000611c"]:::gen
  n0000b7e4["sub_0000b7e4\n0x0000b7e4"]:::gen
  n000084cc["sub_000084cc\n0x000084cc"]:::gen
  n000086d4["sub_000086d4\n0x000086d4"]:::gen
  n00005d20["sub_00005d20\n0x00005d20"]:::gen
  n00002078["sub_00002078\n0x00002078"]:::gen
  n000201bc --> n00020134
  n000201bc --> n000200a0
  n000215ac --> n00021878
  n000209b4 --> n000200a0
  n00020498 --> n000200a0
  n00020134 --> n00004f78
  n000200a0 --> n0001ffd4
  n000215ac --> n000099f0
  n00021878 --> n00021378
  n00021878 --> n00011274
  n00021878 --> n000112a0
  n00021878 --> n00023a98
  n00021878 --> n00023ba4
  n00021878 --> n00004f78
  n00023d28 --> n000112a0
  n00023d28 --> n00023ba4
  n00023d28 --> n00011274
  n00023d28 --> n00004f78
  n000209b4 --> n00004f78
  n000209b4 --> n0000ae1c
  n000209b4 --> n00004f58
  n000209b4 --> n00020478
  n000209b4 --> n0002fd80
  n000209b4 --> n0000aa04
  n000209b4 --> n00006e50
  n00020498 --> n00004f78
  n00020498 --> n0000ae1c
  n00020498 --> n00004f58
  n00020498 --> n00020478
  n00020498 --> n0002fd80
  n00020498 --> n0000aa04
  n00020498 --> n00006e50
  n000251f4 --> n00024ac8
  n000251f4 --> n00025044
  n00024ae4 --> n00009818
  n00024ae4 --> n00025c3c
  n00024ae4 --> n00011274
  n00024ae4 --> n00006e50
  n00024ae4 --> n00004f78
  n00024ae4 --> n00024080
  n00024ae4 --> n0002fd80
  n00007c10 --> n00004f78
  n00007c10 --> n00009570
  n00007c10 --> n0000611c
  n00007c10 --> n0000b7e4
  n00007c10 --> n0000aa04
  n00007c10 --> n000084cc
  n00007c10 --> n000086d4
  n00005e20 --> n00005d20
  n00005e20 --> n00002078
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
  classDef tron fill:#ffe9b3,stroke:#963
```
