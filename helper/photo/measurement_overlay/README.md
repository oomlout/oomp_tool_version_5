# Photo measurement audit



[Interactive guide](documentation.html) · [All helpers](../../README.md)

# photo/measurement_overlay

Map a silhouette to the original image using the recorded landmarks.

Avoid when calibration landmarks are unavailable.

## Source files relative to the project root

- [`helper/photo/measurement_overlay/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example photo/measurement_overlay
python action_helper.py test photo/measurement_overlay
python action_helper.py docs photo/measurement_overlay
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
  parameters:
    photo: example.jpg
    recipe: knife
    trace_divisor: 8
    axis_px:
    - 0
    - 1
    scale_path_px:
    - - 10
      - 10
    - - 10
      - 130
    reference_length_mm: 120
    features: []
    checks: Check length.
image_size:
- 1800
- 2400
```

## Expected result

SVG overlay and Markdown audit.

## Parameters

- part (mapping, required) Resolved OOMP record with title, ID and millimetre segments.
- image_size (array, required) Original pixel width and height.

## Selection

```json
{"fields": {"model_kind": ["photo_reference"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Photo measurement audit

Map a silhouette to the original image using the recorded landmarks.

Absolute accuracy depends on calibration and perspective.

## Local dependencies

- [`tool_model.py`](../../../tool_model.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
