# Tape measure

![Tape measure](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/tape_measure

Build the tape measure from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/tape_measure/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/tape_measure
python action_helper.py test three_d/tape_measure
python action_helper.py docs three_d/tape_measure
```

## Example input

```yaml
width_mm: 69
height_mm: 72
depth_mm: 40
corner_mm: 12
face_depth_mm: 0.6
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- width_mm (number, mm, required, min 0.001) Width.
- height_mm (number, mm, required, min 0.001) Height.
- depth_mm (number, mm, required, min 0.001) Depth.
- corner_mm (number, mm, required, min 0.001) Corner.
- face_depth_mm (number, mm, required, min 0.001) Face depth.

## Selection

```json
{"fields": {"model_kind": ["tape_measure"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Tape measure

Build the tape measure from the supplied dimensions.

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
