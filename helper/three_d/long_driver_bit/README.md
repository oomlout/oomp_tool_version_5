# Long driver bit

![Long driver bit](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/long_driver_bit

Build the long driver bit from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/long_driver_bit/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/long_driver_bit
python action_helper.py test three_d/long_driver_bit
python action_helper.py docs three_d/long_driver_bit
```

## Example input

```yaml
length_mm: 89
across_flats_mm: 6.35
tip_length_mm: 8
tip_diameter_mm: 3.2
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- length_mm (number, mm, required, min 0.001) Length.
- across_flats_mm (number, mm, required, min 0.001) Across flats.
- tip_length_mm (number, mm, required, min 0.001) Tip length.
- tip_diameter_mm (number, mm, required, min 0.001) Tip diameter.

## Selection

```json
{"fields": {"model_kind": ["long_driver_bit"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Long driver bit

Build the long driver bit from the supplied dimensions.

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
