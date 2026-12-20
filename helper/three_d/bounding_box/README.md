# Bounding box

![Bounding box](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/bounding_box

Build the bounding box from the supplied dimensions.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/bounding_box/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/bounding_box
python action_helper.py test three_d/bounding_box
python action_helper.py docs three_d/bounding_box
```

## Example input

```yaml
dimensions_mm:
- 155
- 100
- 24
material: yellow
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- dimensions_mm (array, mm, required) Dimensions.
- material (string, default yellow) Material.

## Selection

```json
{"fields": {"model_kind": ["box"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Bounding box

Build the bounding box from the supplied dimensions.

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
