# Open spanner

![Open spanner](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/open_spanner

Build the open spanner from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/open_spanner/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/open_spanner
python action_helper.py test three_d/open_spanner
python action_helper.py docs three_d/open_spanner
```

## Example input

```yaml
across_flats_mm: 7
length_mm: 80
head_width_mm: 15
thickness_mm: 2.7
shank_width_mm: 6
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- across_flats_mm (number, mm, required, min 0.001) Across flats.
- length_mm (number, mm, required, min 0.001) Length.
- head_width_mm (number, mm, required, min 0.001) Head width.
- thickness_mm (number, mm, required, min 0.001) Thickness.
- shank_width_mm (number, mm, required, min 0.001) Shank width.

## Selection

```json
{"fields": {"model_kind": ["open_spanner"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Open spanner

Build the open spanner from the supplied dimensions.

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
