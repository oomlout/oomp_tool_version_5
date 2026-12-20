# Cordless drill and impact driver

![Cordless drill and impact driver](examples/01_typical/preview.svg)
![Cordless drill and impact driver](examples/02_single_light/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/cordless_driver

Build a bare pistol-grip tool using the shared shoe, grip and motor with a selectable nose.

Avoid when modelling a battery interface, operating chuck or production holder without physical measurements.

## Source files relative to the project root

- [`helper/three_d/cordless_driver/working.py`](working.py)
- [`helper/three_d/cordless_driver/compact.py`](compact.py)
- [`helper/three_d/cordless_driver/lettering.py`](lettering.py)
- [`helper/three_d/cordless_driver/single_light.py`](single_light.py)

## Run from the repository root

```sh
python action_helper.py example three_d/cordless_driver
python action_helper.py test three_d/cordless_driver
python action_helper.py docs three_d/cordless_driver
```

## Example input

```yaml
interface: hex
body_length_mm: 100
motor_end_mm: 55
height_mm: 200
head_diameter_mm: 60
width_mm: 60
shoe_length_mm: 94
drive_mm: 6.35
```

## Expected result

A list of coloured millimetre segments, laid flat for the side silhouette.

## Parameters

- housing_profile (string, default standard, choices ['standard', 'compact', 'single_light']) Choose the standard shell, four-screw compact body or round vented housing with a lower light.
- plate_code (string, default ) Optional short model identifier on the single-light identification plate.
- rear_overhang_mm (number, mm, default 8, min 0, max 15) Distance behind the motor before the grip offset is applied.
- interface (string, required, choices ['hex', 'chuck']) Front assembly style.
- body_length_mm (number, mm, required, min 90, max 260) Rear of motor to front face of drive.
- motor_end_mm (number, mm, required, min 49, max 145) Start of the hammer or gear housing from the rear.
- height_mm (number, mm, required, min 180, max 230) Shoe underside to top of motor.
- head_diameter_mm (number, mm, required, min 52, max 70) Width across the rear motor housing, modelled as a circular cap.
- width_mm (number, mm, required, min 54, max 86) Overall width at the shoe.
- shoe_length_mm (number, mm, required, min 85, max 120) Simplified battery foot length.
- grip_shift_mm (number, mm, default 0, min -5, max 42) Common fore and aft offset applied to the grip and foot.
- drive_mm (number, mm, required, min 4, max 16) Nominal across flats or maximum chuck opening.
- housing (string, default graphite) Tool palette entry for the housing.
- accent (string, default papaya) Tool palette entry for the controls.
- badge (boolean, default False) Add the DeWalt identification plaque.
- badge_finish (string, default lens) Palette entry for raised lettering.
- grip_profile (array, default [[27, -1, 52, 42], [35, 4, 46, 37], [40, 6, 43, 35], [54, 6, 43, 35], [67, 6, 47, 37], [78, 9, 52, 39], [93, 13, 56, 38], [100, 14, 63, 38], [107, 14, 60, 37]]) Shared reference grip stations in mm as height, rear, front and thickness.

## Selection

```json
{"fields": {"model_kind": ["cordless_driver"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The driver rests on its side in CAD. The head runs along Y, height is negative X and the lateral dimension is Z. A 90 degree Y rotation stands it upright in Blender. Reuse the grip stations unless measurements indicate another handle. Nominal drive markings are shallow face details. There are no mating rails, internal mechanisms, removable battery or belt clip.

The compact profile shares the grip loft, drive and badge code with the standard body. A broad cover sets the measured rear width. The outer shoe establishes a separate base width. Only the small rear tab reaches the overhang datum. The front recess and side vents describe the visible shape. The workshop comparison uses front, rear and side views of the bare tool, with a separate test for each measured width.

The single_light profile uses a round vented cover, a lamp below the drive, a Type 1 style plate and a partly open shoe. The second example checks the CAD envelope, lamp count and location, caliper width, interface choice and portable YAML round trip. The side and rear photos show different markings. A separate plate on each face keeps the rear grip and both labels clear. See [the drill and driver guide](../../../DRILL_DRIVER_GUIDE.md) for evidence and rebuild steps.

The oblique gallery thumbnails omit small ribs, lettering and through-pins because their full projected shapes would show through the housing. Inspect the Blender images for these details. The underlying recipe and printable silhouette still include them.

## Local dependencies

- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/cordless_driver/compact.py`](../../../helper/three_d/cordless_driver/compact.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
