# Cordless driver profiles

![Cordless driver profiles](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/cordless_driver

Separate axial length and overall span on a drill, impact driver or glue gun.

Avoid when the source model uses a different orientation.

## Source files relative to the project root

- [`helper/dimension/cordless_driver/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example dimension/cordless_driver
python action_helper.py test dimension/cordless_driver
python action_helper.py docs dimension/cordless_driver
```

## Example input

```yaml
part:
  print_title: Example impact driver
  oomp_id: tool_example_impact
  side_detail_patterns:
    - Trigger
    - Reversing switch
    - Hammer case
    - Nose bumper
    - Quick release collar
    - Cooling slot 1 *
    - Battery shoe
    - Foot vent *
  parameters:
    interface: hex
    body_length_mm: 100
    motor_end_mm: 55
    height_mm: 200
    head_diameter_mm: 60
    width_mm: 60
    shoe_length_mm: 94
    drive_mm: 6.35
```

## Expected result

Side, front and top views with optional visible details on screen or A4.

## Parameters

- part (mapping, required) Resolved OOMP record with title, ID and millimetre segments.
- segments (array, optional) Optional alternative geometry in mm.
- label (string, default External tool reference) Interpretation of the dimensions.
- paper (string, default standalone, choices ['standalone', 'a4']) Screen layout or landscape A4.

## Selection

```json
{"fields": {"model_kind": ["cordless_driver"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The side view uses the nose as the datum. The motor length starts at the rear of the head, while the overall span includes the battery shoe. Compare the 100 mm and 108 mm dimensions in the impact example. Front and top views merge projected overlaps so the silhouette stays legible. The A4 views share a scale and a 50 mm print check. Standalone panels scale independently.

The example test parses both SVGs and checks that the shoe projection survives. The paper view is a reference for measurement, with no allowance for a battery, clip or holder tolerance.

List component names or shell-style patterns in side_detail_patterns from farthest to nearest. An empty selection gives just the silhouette. A nested list joins pieces of one moulding before drawing it. The full projection sets the dimensions. The renderer clips fine strokes against nearer layers and the outer edge, leaving a single perimeter and no reverse lettering. Tests cover a crossing seam, the 108 mm span with only the collar selected and an unknown name.

## Local dependencies

- [`helper/three_d/one_plus.py`](../../../helper/three_d/one_plus.py)
- [`helper/three_d/cordless_driver/percussion.py`](../../../helper/three_d/cordless_driver/percussion.py)
- [`helper/three_d/glue_gun/working.py`](../../../helper/three_d/glue_gun/working.py)
- [`helper/three_d/battery_pack/markings.py`](../../../helper/three_d/battery_pack/markings.py)
- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`tool_model.py`](../../../tool_model.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`helper/dimension/tool_orthographic/sheet.py`](../../../helper/dimension/tool_orthographic/sheet.py)
- [`helper/dimension/a4.py`](../../../helper/dimension/a4.py)
- [`helper/dimension/oomlout-LOGO-unshaded-vector.svg`](../../../helper/dimension/oomlout-LOGO-unshaded-vector.svg)
- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
- [`helper/dimension/tool_orthographic/working.py`](../../../helper/dimension/tool_orthographic/working.py)
- [`helper/three_d/cordless_driver/working.py`](../../../helper/three_d/cordless_driver/working.py)
- [`helper/three_d/cordless_driver/compact.py`](../../../helper/three_d/cordless_driver/compact.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/cordless_driver/helper.yaml`](../../../helper/three_d/cordless_driver/helper.yaml)
