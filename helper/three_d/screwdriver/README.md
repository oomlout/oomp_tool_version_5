# Precision hex screwdriver

![Precision hex screwdriver](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/screwdriver

Build the precision hex screwdriver from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/screwdriver/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/screwdriver
python action_helper.py test three_d/screwdriver
python action_helper.py docs three_d/screwdriver
```

## Example input

```yaml
shaft_diameter_mm: 3
shaft_length_mm: 60
handle_length_mm: 97
handle_diameter_mm: 18
across_flats_mm: 2
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- shaft_diameter_mm (number, mm, required, min 0.001) Shaft diameter.
- shaft_length_mm (number, mm, required, min 0.001) Shaft length.
- handle_length_mm (number, mm, required, min 0.001) Handle length.
- handle_diameter_mm (number, mm, required, min 0.001) Handle diameter.
- across_flats_mm (number, mm, required, min 0.001) Across flats.
- tip_length_mm (number, mm, optional, min 0.001) tip length mm

## Selection

```json
{"fields": {"model_kind": ["wera"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Precision hex screwdriver

Build the precision hex screwdriver from the supplied dimensions.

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
