# Battery elevations

![Battery elevations](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/battery_pack

Draw the side, post or slide and end details of a cordless pack.

Avoid when the tool is a bare driver or the interface needs a fit drawing.

## Source files relative to the project root

- [`helper/dimension/battery_pack/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/battery_pack
python action_helper.py test dimension/battery_pack
python action_helper.py docs dimension/battery_pack
```

## Example input

```yaml
part:
  print_title: XR battery pack
  oomp_id: tool_battery_pack_example
  parameters:
    length_mm: 115
    width_mm: 80
    height_mm: 68
    shoulder_mm: 49
    rail_width_mm: 52
    rail_end_mm: 93
    latch_x_mm: 38
    latch_width_mm: 24
    contact_offsets_mm: [-12, -5.5, 0, 5.5, 12]
    release_width_mm: 41
    gauge_width_mm: 36
    capacity_ah: 4
    model_code: DCB182
    shell: grip rubber
    accent: yellow
  detail_patterns:
    side:
      - Lower shell
      - Deck
      - Slide core
      - Guide flange
      - Release hood
      - Latch
      - Panel lip -1
      - Plaque -1
      - Grip pad -1
      - Grip rib -1 *
    top:
      - Deck
      - Release hood
      - Release paddle
      - Paddle ridge *
      - Guide flange
      - Terminal bridge
      - Terminal finger *
      - Latch
      - Latch rib *
    gauge:
      - Lower shell
      - Gauge housing
      - Rear rib *
      - Gauge rim
      - Check button
      - Indicator *
      - Terminal finger *
    release:
      - Lower shell
      - Front rib *
      - Release hood
      - Release paddle
      - Paddle ridge *
```

## Expected result

Three orthographic projections, with a fourth end view on the A4 sheet.

## Parameters

- part (mapping, required) Battery part with its ID, rating and resolved geometry.
- label (string, default External tool reference) Reference drawing label.
- paper (string, default standalone, choices ['standalone', 'a4']) Screen or A4 views.

## Selection

```json
{"fields": {"model_kind": ["battery_pack"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Use the full solid projection for all measured spans. The same foreground clipping and OOBB sheets as the driver hide reverse markings and remove buried edges. The detail_patterns entries follow painting order within each elevation. Plan and side keep the release on the left. The photograph comparison uses independent cameras.

The example checks both SVG formats, visible strokes, four paper views, envelope, scale and print bar. The slide, release and shoulder are reference shapes only.

## Local dependencies

- [`helper/three_d/one_plus.py`](../../../helper/three_d/one_plus.py)
- [`helper/three_d/one_plus_battery/working.py`](../../../helper/three_d/one_plus_battery/working.py)
- [`helper/dimension/cordless_driver/working.py`](../../../helper/dimension/cordless_driver/working.py)
- [`helper/dimension/tool_orthographic/sheet.py`](../../../helper/dimension/tool_orthographic/sheet.py)
- [`helper/dimension/tool_orthographic/working.py`](../../../helper/dimension/tool_orthographic/working.py)
- [`helper/dimension/a4.py`](../../../helper/dimension/a4.py)
- [`helper/dimension/oomlout-LOGO-unshaded-vector.svg`](../../../helper/dimension/oomlout-LOGO-unshaded-vector.svg)
- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
- [`helper/three_d/battery_pack/helper.yaml`](../../../helper/three_d/battery_pack/helper.yaml)
- [`helper/three_d/battery_pack/working.py`](../../../helper/three_d/battery_pack/working.py)
- [`helper/three_d/battery_pack/flexvolt.py`](../../../helper/three_d/battery_pack/flexvolt.py)
- [`helper/three_d/battery_pack/powerstack_mid.py`](../../../helper/three_d/battery_pack/powerstack_mid.py)
- [`helper/three_d/battery_pack/powerstack.py`](../../../helper/three_d/battery_pack/powerstack.py)
- [`helper/three_d/battery_pack/mid_xr.py`](../../../helper/three_d/battery_pack/mid_xr.py)
- [`helper/three_d/battery_pack/compact.py`](../../../helper/three_d/battery_pack/compact.py)
- [`helper/three_d/battery_pack/compact_classic.py`](../../../helper/three_d/battery_pack/compact_classic.py)
- [`helper/three_d/battery_pack/compact_legacy.py`](../../../helper/three_d/battery_pack/compact_legacy.py)
- [`helper/three_d/battery_pack/slide.py`](../../../helper/three_d/battery_pack/slide.py)
- [`helper/three_d/battery_pack/markings.py`](../../../helper/three_d/battery_pack/markings.py)
- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/cordless_driver/working.py`](../../../helper/three_d/cordless_driver/working.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
