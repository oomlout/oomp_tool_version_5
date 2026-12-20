# Stepped cylindrical body

![Stepped cylindrical body](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/stepped_body

Build the stepped cylindrical body from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/stepped_body/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/stepped_body
python action_helper.py test three_d/stepped_body
python action_helper.py docs three_d/stepped_body
```

## Example input

```yaml
diameters_mm:
- 5.4
- 7.5
- 9
- 28
lengths_mm:
- 17
- 4
- 7
- 41.5
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- diameters_mm (array, mm, required) Diameters.
- lengths_mm (array, mm, required) Lengths.
- end_diameters_mm (array, mm, optional) Optional taper at the end of each section.

## Selection

```json
{"fields": {"model_kind": ["stepped_body"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Stepped cylindrical body

Build the stepped cylindrical body from the supplied dimensions.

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
