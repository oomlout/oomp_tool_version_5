# Marker pen

![Marker pen](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/marker

Build the marker pen from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/marker/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/marker
python action_helper.py test three_d/marker
python action_helper.py docs three_d/marker
```

## Example input

```yaml
diameter_mm: 13
length_mm: 137
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- diameter_mm (number, mm, required, min 0.001) Diameter.
- length_mm (number, mm, required, min 0.001) Length.

## Selection

```json
{"fields": {"model_kind": ["marker"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Marker pen

Build the marker pen from the supplied dimensions.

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
