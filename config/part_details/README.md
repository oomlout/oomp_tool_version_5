# Tool definitions

See the [Blender guide](../../BLENDER.md) for camera, lighting and material selection. The [stapler definition](tool_stapler_draper_8692/working.yaml) selects a studio scene and a top view.

Start with one folder per item. Its name must equal all populated `taxonomy_1` through `taxonomy_15` tokens joined with underscores. Use lowercase tokens and quote numbers and YAML keywords. The [tool guide](../../BUILD.md) covers identity, generation, validation and source documents.

## Choose an example

The [drill and driver guide](../../DRILL_DRIVER_GUIDE.md) covers reference photos, measurement, modelling and review.

- [DCB182 Type 2](tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/working.yaml) for a detailed pack with a reusable slide, gauge, seven views and a comparison. Follow the [battery guide](../../BATTERY_GUIDE.md) for the next pack.
- [DCBP034 POWERSTACK](tool_battery_pack_18_volt_dewalt_xr_1_7_amp_hour_powerstack_dewalt_dcbp034/working.yaml) for a compact pack with a fractional rating
- [DCB548 FLEXVOLT](tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_12_amp_hour_dewalt_dcb548/working.yaml) for dual-voltage ratings and the [workbench scene](../../BLENDER.md#workbench-scene)
- [Charger catalogue entry](tool_battery_charger_dewalt_xr_4_amp_dewalt_dcb1104_gb/working.yaml) for identification and sourcing before measurements are available
- [Trim router](tool_router_trim_18_volt_dewalt_xr_geebood_fk_xbj/working.yaml) for measured surfaces, a translucent sole, six photo pairs and a partially filled worksheet
- [Impact driver](tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml) for a hex drive, five Blender views and a review sheet
- [DCF787 Type 1](tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/working.yaml) for the single lamp, layered side drawing, caliper readings and workshop comparison
- [Combi drill](tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778/working.yaml) for the same body helper with a chuck and torque collar
- [Ryobi R18PD3](tool_drill_hammer_18_volt_ryobi_one_plus_ryobi_r18pd3/working.yaml) and [R18GLU](tool_glue_gun_18_volt_ryobi_one_plus_ryobi_r18glu/working.yaml) for a shared socket, separate foot dimensions and optional front and top detail layers
- [RB18L13](tool_battery_pack_18_volt_ryobi_one_plus_1_3_amp_hour_ryobi_rb18l13/working.yaml) and [RB18L50](tool_battery_pack_18_volt_ryobi_one_plus_5_amp_hour_ryobi_rb18l50/working.yaml) for a shared post across two case heights
- [Bounding box](tool_stapler_draper_8692/working.yaml) for a measured X, Y and Z envelope
- [Photo trace](tool_side_cutters_110_mm_length_red/working.yaml) for measured landmarks, materials and a scale audit
- [Hex key](tool_hex_key_2_mm/working.yaml) for a parametric model

For a new tool, use Add Item in the [local browser](../../webserver/README.md) or create a file by hand. For example, a new catalogue entry in `config/part_details/tool_clamp_example/working.yaml` can begin with

```yaml
taxonomy_1: tool
taxonomy_2: clamp
taxonomy_15: example
title: Example clamp
holder_required: false
model_kind: catalogue
```

Keep measurements, units, confidence, model choice, sources and drawing options in this mapping. Store original photos, PDFs and research notes beside it. The build publishes those assets into the part folder. Leave shared references under `source_file/tool_references`. Keep the stable holder lookup key and any legacy ID when editing an existing tool.

Run `python action_make_all.py --filter tool_clamp_example` after adding this example. Inspect both generated YAML stages. Removing a definition does not delete old outputs. The manifest controls the active catalogue. Avoid duplicate entries in the root legacy `working_manual.yaml`.
