# Tool definitions

Start with one folder per item. Its name must equal all populated `taxonomy_1` through `taxonomy_15` tokens joined with underscores. Use lowercase tokens and quote numbers and YAML keywords. The [tool guide](../../BUILD.md) covers identity, generation, validation and source documents.

## Choose an example

- [Catalogue entry](tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/working.yaml) for identification and sourcing before measurements are available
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
