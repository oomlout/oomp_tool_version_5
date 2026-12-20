# Tool orthographic views

![Tool orthographic views](examples/01_typical/preview.svg)
![Tool orthographic views](examples/02_a4/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# dimension/tool_orthographic

Show plan, side and end views of a resolved tool or clearance.

Avoid when manufacturing tolerances are required.

## Source files relative to the project root

- [`helper/dimension/tool_orthographic/working.py`](working.py)
- [`helper/dimension/tool_orthographic/sheet.py`](sheet.py)

## Run from the repository root

```sh
python action_helper.py example dimension/tool_orthographic
python action_helper.py test dimension/tool_orthographic
python action_helper.py docs dimension/tool_orthographic
```

## Example input

```yaml
part:
  oomp_id: example_tool
  title: Reference block
  oobb_details:
    segments:
    - shape: cube
      size:
      - 45
      - 120
      - 20
      pos:
      - 0
      - 0
      - 0
      rot:
      - 0
      - 0
      - 0
```

## Expected result

Standalone or landscape A4 SVG.

## Parameters

- part (mapping, required) Resolved OOMP record with title, ID and millimetre segments.
- segments (array, optional) Optional alternative geometry in mm.
- label (string, default External tool reference) Interpretation of the dimensions.
- paper (string, default standalone, choices ['standalone', 'a4']) Screen layout or landscape A4.

## Selection

```json
{"fields": {"model_kind": ["box", "caliper", "combination_spanner", "double_ended_bit", "hex_key", "holder_envelope", "long_driver_bit", "marker", "olfa_can", "open_spanner", "photo_reference", "picquic_sixpac", "pritt_stick", "stepped_body", "tape_measure", "timer_disc", "wera"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Tool orthographic views

Show plan, side and end views of a resolved tool or clearance.

Do not infer manufacturing tolerances from an envelope.

The panel and paper view functions accept optional open seam paths in model coordinates. The default examples keep their original outlines. The cordless driver examples exercise the extra strokes using the same scale and centre as the contour.

## Local dependencies

- [`tool_model.py`](../../../tool_model.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`helper/dimension/tool_orthographic/sheet.py`](../../../helper/dimension/tool_orthographic/sheet.py)
- [`helper/dimension/a4.py`](../../../helper/dimension/a4.py)
- [`helper/dimension/oomlout-LOGO-unshaded-vector.svg`](../../../helper/dimension/oomlout-LOGO-unshaded-vector.svg)
- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
