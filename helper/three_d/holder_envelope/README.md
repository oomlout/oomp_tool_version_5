# Holder envelope

![Holder envelope](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/holder_envelope

Use the source pocket as a clearance reference when the physical shape is unknown.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/holder_envelope/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/holder_envelope
python action_helper.py test three_d/holder_envelope
python action_helper.py docs three_d/holder_envelope
```

## Example input

```yaml
profile:
- h: 100
  pos:
  - 0
  - 0
  - 0
  r: 6
  rot:
  - -90
  - 0
  - 0
  shape: cylinder
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- profile (array, required) Profile.

## Selection

```json
{"fields": {"model_kind": ["holder_envelope"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Holder envelope

Use the source pocket as a clearance reference when the physical shape is unknown.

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
