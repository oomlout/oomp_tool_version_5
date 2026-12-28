# Fixed-depth cordless trim router

![Fixed-depth cordless trim router](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/trim_router

Model the vertical trim router with its clear sole, wraparound pad and empty slide.

Avoid when a moving plunge assembly or an accurate collet or battery interface is required.

## Source files relative to the project root

- [`helper/three_d/trim_router/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/trim_router
python action_helper.py test three_d/trim_router
python action_helper.py docs three_d/trim_router
```

## Example input

```yaml
height_mm: 171
shoe_width_mm: 75
sleeve_diameter_mm: 75.5
base_width_mm: 88
base_depth_mm: 82.5
base_thickness_mm: 12
axis_offset_mm: 5.5
opening_diameter_mm: 33
screw_pitch_x_mm: 70
screw_pitch_y_mm: 64
motor_diameter_mm: 65
sleeve_bottom_mm: 57
sleeve_top_mm: 104
shoe_depth_mm: 108
channel_width_mm: 52
nameplate: GGEEBOOD
code: FK-XBJ
```

## Expected result

Coloured exterior components in millimetres, including translucent base components.

## Parameters

- height_mm (number, mm, required, min 165, max 180) Sole to empty battery shoe.
- shoe_width_mm (number, mm, required, min 73, max 78) Outside width across yellow shoe.
- sleeve_diameter_mm (number, mm, required, min 74, max 78) Outside padded diameter.
- base_width_mm (number, mm, required, min 86, max 94) Sole across the clamp.
- base_depth_mm (number, mm, required, min 81, max 88) Sole from front to back.
- base_thickness_mm (number, mm, required, min 11, max 13) Height of ribbed plate.
- axis_offset_mm (number, mm, required, min 4, max 6) Spindle behind centre of plate.
- opening_diameter_mm (number, mm, required, min 31, max 35) Clear aperture.
- screw_pitch_x_mm (number, mm, required, min 68, max 72) Transverse screw pitch.
- screw_pitch_y_mm (number, mm, required, min 62, max 66) Longitudinal screw pitch.
- motor_diameter_mm (number, mm, required, min 63, max 65) Aluminium can diameter.
- sleeve_bottom_mm (number, mm, required, min 55, max 60) Lower edge of front pad.
- sleeve_top_mm (number, mm, required, min 103, max 106) Upper edge of pad.
- shoe_depth_mm (number, mm, required, min 106, max 113) Length including switch housing, before the raised control markings.
- channel_width_mm (number, mm, required, min 50, max 54) Battery channel entrance width.
- nameplate (string, required) Side badge lettering.
- code (string, required) Model marking.

## Selection

```json
{"fields": {"model_kind": ["trim_router"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The underside photo supplies the offset and screw pattern. The clamp faces negative Y. Measure across the two yellow Shell pieces and the black Pad pieces. The tests check both spans independently of the plate, overall height, a closed union and clear material export. The slide and spindle are visual approximations.

The long shoe dimension runs along Y. Its ends move equally about the switch offset as the length changes. The bridge is 9 mm shorter and the raised control markings extend 0.7 mm beyond the pod. Check the short yellow cheek span independently.

## Local dependencies

- [`helper/three_d/battery_pack/working.py`](../../../helper/three_d/battery_pack/working.py)
- [`helper/three_d/battery_pack/markings.py`](../../../helper/three_d/battery_pack/markings.py)
- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
