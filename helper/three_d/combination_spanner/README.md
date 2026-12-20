# Ring and open spanner

![Ring and open spanner](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/combination_spanner

Build the ring and open spanner from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/combination_spanner/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/combination_spanner
python action_helper.py test three_d/combination_spanner
python action_helper.py docs three_d/combination_spanner
```

## Example input

```yaml
across_flats_mm: 8
length_mm: 145
ring_width_mm: 12.1
jaw_width_mm: 17.5
ring_thickness_mm: 7
jaw_thickness_mm: 5
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- across_flats_mm (number, mm, required, min 0.001) Across flats.
- length_mm (number, mm, required, min 0.001) Length.
- ring_width_mm (number, mm, required, min 0.001) Ring width.
- jaw_width_mm (number, mm, required, min 0.001) Jaw width.
- ring_thickness_mm (number, mm, required, min 0.001) Ring thickness.
- jaw_thickness_mm (number, mm, required, min 0.001) Jaw thickness.
- shank_width_mm (number, mm, optional, min 0.001) shank width mm

## Selection

```json
{"fields": {"model_kind": ["combination_spanner"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Ring and open spanner

Build the ring and open spanner from the supplied dimensions.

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
