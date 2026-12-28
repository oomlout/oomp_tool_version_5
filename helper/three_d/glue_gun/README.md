# ONE+ cordless glue gun

![ONE+ cordless glue gun](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/glue_gun

Draw a fixed glue gun with a top feed window and post socket.

Avoid when the design needs a functional heater, internal feed or plug dimensions.

## Source files relative to the project root

- [`helper/three_d/glue_gun/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/glue_gun
python action_helper.py test three_d/glue_gun
python action_helper.py docs three_d/glue_gun
```

## Example input

```yaml
housing: one plus lime
accent: charcoal
plate_code: R18GLU
body_length_mm: 197
height_mm: 168
slope_deg: 7
head_diameter_mm: 47
nozzle_diameter_mm: 20
nozzle_opening_mm: 3
feed_diameter_mm: 11
heel_mm: -12
width_mm: 72
shoe_length_mm: 131
socket_offset_mm: 36
socket_width_mm: 29
socket_length_mm: 35
grip_profile:
  - [21, 3, 48, 39]
  - [31, 3, 42, 37]
  - [54, 5, 44, 36]
  - [67, 7, 45, 36]
  - [74, 8, 57, 37]
  - [88, 10, 59, 36]
  - [110, 13, 62, 36]
  - [124, 12, 65, 38]
  - [133, 3, 75, 41]
grip_screws:
  - [23, 92, 18.2]
  - [40, 69, 18.7]
```

## Expected result

External housing in millimetres, on its side.

## Parameters

- slope_deg (number, degrees, required, min 4, max 10) Downward inclination along the feed axis.
- heel_mm (number, mm, required, min -24, max 35) Heel offset from the housing rear.
- socket_offset_mm (number, mm, required, min 30, max 42) Centre of socket from heel.
- socket_width_mm (number, mm, required, min 24, max 34) Estimated transverse aperture.
- socket_length_mm (number, mm, required, min 30, max 40) Estimated fore and aft aperture.
- grip_screws (array, required) Screw centres as Y, height and outside half width in mm.
- housing (string, required) Shell finish.
- accent (string, required) Control finish.
- plate_code (string, required) Short model marking.
- body_length_mm (number, mm, required, min 170, max 205) Rear to nozzle tip along the base.
- height_mm (number, mm, required, min 155, max 180) Standing height.
- head_diameter_mm (number, mm, required, min 43, max 52) Maximum rear housing width.
- nozzle_diameter_mm (number, mm, required, min 17, max 24) Widest nozzle section.
- nozzle_opening_mm (number, mm, required, min 2, max 4) Nozzle hole diameter.
- feed_diameter_mm (number, mm, required, min 10, max 12) Nominal stick diameter.
- width_mm (number, mm, required, min 68, max 78) Empty foot width.
- shoe_length_mm (number, mm, required, min 120, max 138) Empty foot length.
- grip_profile (array, required) Grip stations in mm as height, rear, front and width.

## Selection

```json
{"fields": {"model_kind": ["glue_gun"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The foot remains level and shares the ONE+ socket and handle routines with the drill. Set the heater and tip along the feed axis first, rotate the entire assembly down, then translate to the measured height. This keeps the inlet-to-tip length independent of the horizontal envelope. Use the empty sole as the height datum. The example checks both lengths, the direction of slope, the rear shell, nozzle root and foot. Openings are shallow and the trigger is fixed.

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
