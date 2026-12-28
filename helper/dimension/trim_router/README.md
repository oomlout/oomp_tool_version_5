# Trim router measurements

![Trim router measurements](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/trim_router

Separate the measured plate and shoe surfaces from the external silhouette.

Avoid when a hole drilling template or a moving tool envelope is required.

## Source files relative to the project root

- [`helper/dimension/trim_router/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/trim_router
python action_helper.py test dimension/trim_router
python action_helper.py docs dimension/trim_router
```

## Example input

```yaml
part:
  oomp_id: tool_router_trim_18_volt_dewalt_xr_geebood_fk_xbj
  print_title: GGEEBOOD FK-XBJ
  parameters:
    height_mm: 171
    shoe_width_mm: 75
    sleeve_diameter_mm: 75.5
    base_width_mm: 88
    base_depth_mm: 82.5
    base_thickness_mm: 12
    axis_offset_mm: 5.5
    opening_diameter_mm: 33
    screw_pitch_x_mm: 70
    screw_pitch_y_mm: 64
    motor_diameter_mm: 65
    sleeve_bottom_mm: 57
    sleeve_top_mm: 104
    shoe_depth_mm: 108
    channel_width_mm: 52
    nameplate: GGEEBOOD
    code: FK-XBJ
```

## Expected result

SVG front, side and underside views with measured datums.

## Parameters

- part (mapping, required) Resolved trim router with outline dimensions.
- paper (string, default standalone, choices ['standalone', 'a4']) Output format.
- label (string, default External tool reference) Reference drawing label.

## Selection

```json
{"fields": {"model_kind": ["trim_router"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The side includes the switch pod. Isolate the sole and upper housing before projecting the other two views. The tests check the measured spans in the standalone and A4 output and parse both documents. Never derive a drilling template from these photographs.

## Local dependencies

- [`helper/dimension/cordless_driver/working.py`](../../../helper/dimension/cordless_driver/working.py)
- [`helper/dimension/tool_orthographic/sheet.py`](../../../helper/dimension/tool_orthographic/sheet.py)
- [`helper/dimension/tool_orthographic/working.py`](../../../helper/dimension/tool_orthographic/working.py)
- [`helper/dimension/a4.py`](../../../helper/dimension/a4.py)
- [`helper/dimension/oomlout-LOGO-unshaded-vector.svg`](../../../helper/dimension/oomlout-LOGO-unshaded-vector.svg)
- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
- [`helper/three_d/trim_router/helper.yaml`](../../../helper/three_d/trim_router/helper.yaml)
- [`helper/three_d/trim_router/working.py`](../../../helper/three_d/trim_router/working.py)
- [`helper/three_d/battery_pack/working.py`](../../../helper/three_d/battery_pack/working.py)
- [`helper/three_d/battery_pack/markings.py`](../../../helper/three_d/battery_pack/markings.py)
- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
