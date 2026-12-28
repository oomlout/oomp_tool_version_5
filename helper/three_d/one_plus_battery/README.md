# ONE+ tower battery

![ONE+ tower battery](examples/01_typical/preview.svg)
![ONE+ tower battery](examples/02_gauge/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/one_plus_battery

Model the single and double row cases with a keyed post and twin catches.

Avoid when the project needs fabrication dimensions for contacts or latches.

## Source files relative to the project root

- [`helper/three_d/one_plus_battery/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/one_plus_battery
python action_helper.py test three_d/one_plus_battery
python action_helper.py docs three_d/one_plus_battery
```

## Example input

```yaml
length_mm: 135
width_mm: 81
height_mm: 88
shoulder_mm: 36
post_height_mm: 44
post_width_mm: 27
post_length_mm: 32
post_offset_mm: 39
catch_offset_mm: 54
shell: grip rubber
post_colour: charcoal
plate_code: RB18L13
legend: "1.3"
gauge_present: false
```

## Expected result

External reference with the rounded heel at X zero and the bottom at Z zero.

## Parameters

- length_mm (number, mm, required, min 130, max 140) Case including bumpers.
- width_mm (number, mm, required, min 79, max 83) Width over catches.
- height_mm (number, mm, required, min 85, max 110) Base to post top.
- shoulder_mm (number, mm, required, min 34, max 55) Broad shoulder above base.
- post_height_mm (number, mm, required, min 42, max 46) Post above platform.
- post_width_mm (number, mm, required, min 26, max 29) Across post.
- post_length_mm (number, mm, required, min 31, max 34) Heel to toe along post.
- post_offset_mm (number, mm, required, min 37, max 41) Centre of post from heel.
- catch_offset_mm (number, mm, required, min 52, max 56) Latch centre from heel.
- shell (string, required) Lower shell material.
- post_colour (string, required) Post finish.
- plate_code (string, required) Workshop plate identifier.
- legend (string, required) Printed capacity in amp hours.
- gauge_present (boolean, required) Add four windows and the test button at the square end.

## Selection

```json
{}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Use this helper explicitly for stem packs. Keep the post height relative to the landing independent of the main case shoulder. X runs from the rounded heel toward the square end. Confirm the gauge end from a photograph before enabling the windows. The two examples check closed solids, shoulder landing to post top, post cross section, widths over latch ribs and gauge count. Socket depth, contact pads and release travel are illustrative. Never use this exterior as an electrical or mating specification.

## Local dependencies

- [`helper/three_d/one_plus.py`](../../../helper/three_d/one_plus.py)
- [`helper/three_d/battery_pack/markings.py`](../../../helper/three_d/battery_pack/markings.py)
- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`helper/three_d/cordless_driver/working.py`](../../../helper/three_d/cordless_driver/working.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
- [`helper/three_d/battery_pack/working.py`](../../../helper/three_d/battery_pack/working.py)
