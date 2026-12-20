# Holder pocket

![Holder pocket](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# clearance/holder_profile

Draw the separate pocket for a tool with an external model.

Avoid when no holder pocket has been resolved.

## Source files relative to the project root

- [`helper/clearance/holder_profile/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example clearance/holder_profile
python action_helper.py test clearance/holder_profile
python action_helper.py docs clearance/holder_profile
```

## Example input

```yaml
part:
  oomp_id: example_tool
  title: Reference block
  oobb_details:
    segments: &id001
    - shape: cube
      size:
      - 45
      - 120
      - 20
      pos:
      - 0
      - 0
      - 0
      rot:
      - 0
      - 0
      - 0
  holder_profile: *id001
```

## Expected result

Orthographic clearance SVG.

## Parameters

- part (mapping, required) Resolved OOMP record with title, ID and millimetre segments.

## Selection

```json
{"fields": {"clearance_style": ["holder_profile"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Holder pocket

Draw the separate pocket for a tool with an external model.

Use only with resolved holder geometry.

## Local dependencies

- [`tool_model.py`](../../../tool_model.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`helper/dimension/tool_orthographic/sheet.py`](../../../helper/dimension/tool_orthographic/sheet.py)
- [`helper/dimension/a4.py`](../../../helper/dimension/a4.py)
- [`helper/dimension/oomlout-LOGO-unshaded-vector.svg`](../../../helper/dimension/oomlout-LOGO-unshaded-vector.svg)
- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
- [`helper/dimension/tool_orthographic/working.py`](../../../helper/dimension/tool_orthographic/working.py)
