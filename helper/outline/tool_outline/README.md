# Full size plan outline

![Full size plan outline](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# outline/tool_outline

Plot the plan silhouette at 1:1 with a 2 mm margin.

Avoid when a verified cutting template is required.

## Source files relative to the project root

- [`helper/outline/tool_outline/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example outline/tool_outline
python action_helper.py test outline/tool_outline
python action_helper.py docs outline/tool_outline
```

## Example input

```yaml
part:
  oomp_id: example_tool
  title: Reference block
  oobb_details:
    segments:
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
```

## Expected result

True-size SVG.

## Parameters

- part (mapping, required) Resolved OOMP record with title, ID and millimetre segments.

## Selection

```json
{"fields": {"model_kind": ["box", "caliper", "combination_spanner", "double_ended_bit", "hex_key", "holder_envelope", "long_driver_bit", "marker", "olfa_can", "open_spanner", "photo_reference", "picquic_sixpac", "pritt_stick", "stepped_body", "tape_measure", "timer_disc", "wera"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Full size plan outline

Plot the plan silhouette at 1:1 with a 2 mm margin.

The outline follows model geometry. Check physical dimensions before cutting.

## Local dependencies

- [`tool_model.py`](../../../tool_model.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
