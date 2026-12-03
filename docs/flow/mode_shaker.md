# Mode diagram: shaker

**Visual diagram: [mode_shaker.svg](mode_shaker.svg)** (open the file in a browser; orange boxes are the functions the rules spec cites, every box has its ROM address, drawn by `rom/tools/render_flow_svg.py`).


From the decompile by `rom/tools/gen_flow_modes.py` (tag code): 25 nodes (7 roots = functions containing the addresses cited by `rom/rules/modes/shaker.md`), 24 edges, each node one ROM address, each edge a call in the caller body (roots and their direct callees; at most 3 unnamed callees per function, 150 nodes). Orange = root, blue = named, grey = unnamed. The rules text and values are in the spec; this diagram is the code structure behind it.

```mermaid
flowchart LR
  n00001ecc["coil_state_u16_get\n0x00001ecc"]:::root
  n00002078["object_create_in_table_0x35b10_stride_0x28\n0x00002078"]:::root
  n00005fd4["coilgroup_pulse\n0x00005fd4"]:::root
  n01004644["queue_push_0x34c40_score_snd_0x28d_deff_0x86\n0x01004644"]:::root
  n0103070c["coil_8_pulse_by_level\n0x0103070c"]:::root
  n010307a0["adj_0x60_threshold_then_0103070c\n0x010307a0"]:::root
  n0105233c["parse_dollar_hex_string\n0x0105233c"]:::root
  n00004f78["error_log\n0x00004f78"]:::named
  n00001e50["coil_descriptor_get\n0x00001e50"]:::gen
  n00001d88["coil_serial_counter_inc_nonzero\n0x00001d88"]:::gen
  n00001f10["hw_object_init_fields_call_cb\n0x00001f10"]:::gen
  n00005e20["coil_pulse\n0x00005e20"]:::named
  n0001caf0["score_add\n0x0001caf0"]:::named
  n0001aa40["current_player\n0x0001aa40"]:::named
  n00020a90["deff_is_active\n0x00020a90"]:::gen
  n0000b248["task_running\n0x0000b248"]:::named
  n01006704["any_multiball_running\n0x01006704"]:::named
  n000209b4["deff_start\n0x000209b4"]:::named
  n000251f4["snd_play\n0x000251f4"]:::named
  n00007c10["leff_start\n0x00007c10"]:::named
  n00000340["adj_get\n0x00000340"]:::named
  n0002fe30["strcpy\n0x0002fe30"]:::named
  n0002fe4c["strlen\n0x0002fe4c"]:::named
  n0104fb94["hex_digit_value\n0x0104fb94"]:::gen
  n0002d1b4["udiv32\n0x0002d1b4"]:::gen
  n00001ecc --> n00004f78
  n00002078 --> n00001e50
  n00002078 --> n00001d88
  n00002078 --> n00001f10
  n00005fd4 --> n00005e20
  n00005fd4 --> n00004f78
  n01004644 --> n0001caf0
  n01004644 --> n0001aa40
  n01004644 --> n00020a90
  n01004644 --> n0000b248
  n01004644 --> n01006704
  n01004644 --> n000209b4
  n01004644 --> n000251f4
  n01004644 --> n00007c10
  n01004644 --> n010307a0
  n0103070c --> n00001ecc
  n0103070c --> n00002078
  n0103070c --> n00004f78
  n010307a0 --> n00000340
  n010307a0 --> n0103070c
  n0105233c --> n0002fe30
  n0105233c --> n0002fe4c
  n0105233c --> n0104fb94
  n0105233c --> n0002d1b4
  classDef root fill:#ffd9a0,stroke:#a60,stroke-width:2px
  classDef named fill:#d6e9ff,stroke:#336
  classDef gen fill:#eee,stroke:#999
```
