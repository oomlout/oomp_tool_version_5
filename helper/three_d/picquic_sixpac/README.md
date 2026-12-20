# Picquic multi-driver

![Picquic multi-driver](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/picquic_sixpac

Build the picquic multi-driver from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/picquic_sixpac/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/picquic_sixpac
python action_helper.py test three_d/picquic_sixpac
python action_helper.py docs three_d/picquic_sixpac
```

## Example input

```yaml
overall_length_mm: 200
handle_diameter_mm: 32
exposed_bit_length_mm: 57
bit_across_flats_mm: 6.35
shank_diameter_mm: 10
shank_length_mm: 30
bolster_across_flats_mm: 11.1125
bolster_length_mm: 17
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- overall_length_mm (number, mm, required, min 0.001) Overall length.
- handle_diameter_mm (number, mm, required, min 0.001) Handle diameter.
- exposed_bit_length_mm (number, mm, required, min 0.001) Exposed bit length.
- bit_across_flats_mm (number, mm, required, min 0.001) Bit across flats.
- shank_diameter_mm (number, mm, required, min 0.001) Shank diameter.
- shank_length_mm (number, mm, required, min 0.001) Shank length.
- bolster_across_flats_mm (number, mm, required, min 0.001) Bolster across flats.
- bolster_length_mm (number, mm, required, min 0.001) Bolster length.

## Selection

```json
{"fields": {"model_kind": ["picquic_sixpac"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Picquic multi-driver

Build the picquic multi-driver from the supplied dimensions.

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
