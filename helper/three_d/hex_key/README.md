# L-shaped hex key

![L-shaped hex key](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/hex_key

Build the l-shaped hex key from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/hex_key/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/hex_key
python action_helper.py test three_d/hex_key
python action_helper.py docs three_d/hex_key
```

## Example input

```yaml
across_flats_mm: 5
long_arm_mm: 83
short_arm_mm: 33
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- across_flats_mm (number, mm, required, min 0.001) Across flats.
- long_arm_mm (number, mm, required, min 0.001) Long arm.
- short_arm_mm (number, mm, required, min 0.001) Short arm.

## Selection

```json
{"fields": {"model_kind": ["hex_key"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# L-shaped hex key

Build the l-shaped hex key from the supplied dimensions.

Verify measurements and clearances before relying on the model for fit.

## Local dependencies

- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
