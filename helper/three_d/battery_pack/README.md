# XR slide battery pack

![XR slide battery pack](examples/01_typical/preview.svg)
![XR slide battery pack](examples/02_full_badge/preview.svg)
![XR slide battery pack](examples/03_compact_xr/preview.svg)
![XR slide battery pack](examples/04_compact_classic/preview.svg)
![XR slide battery pack](examples/05_compact_legacy/preview.svg)
![XR slide battery pack](examples/06_mid_xr/preview.svg)
![XR slide battery pack](examples/07_powerstack/preview.svg)
![XR slide battery pack](examples/08_powerstack_large/preview.svg)
![XR slide battery pack](examples/09_flexvolt/preview.svg)
![XR slide battery pack](examples/10_flexvolt_vents/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/battery_pack

Model the two-tier XR case, clip, release, indicator, label panels and base.

Avoid when a working electrical or mechanical interface is needed.

## Source files relative to the project root

- [`helper/three_d/battery_pack/working.py`](working.py)
- [`helper/three_d/battery_pack/compact.py`](compact.py)
- [`helper/three_d/battery_pack/compact_classic.py`](compact_classic.py)
- [`helper/three_d/battery_pack/compact_legacy.py`](compact_legacy.py)
- [`helper/three_d/battery_pack/flexvolt.py`](flexvolt.py)
- [`helper/three_d/battery_pack/full_badge.py`](full_badge.py)
- [`helper/three_d/battery_pack/markings.py`](markings.py)
- [`helper/three_d/battery_pack/mid_xr.py`](mid_xr.py)
- [`helper/three_d/battery_pack/powerstack.py`](powerstack.py)
- [`helper/three_d/battery_pack/powerstack_mid.py`](powerstack_mid.py)
- [`helper/three_d/battery_pack/slide.py`](slide.py)

## Run from the repository root

```sh
python action_helper.py example three_d/battery_pack
python action_helper.py test three_d/battery_pack
python action_helper.py docs three_d/battery_pack
```

## Example input

```yaml
length_mm: 115
width_mm: 80
height_mm: 68
shoulder_mm: 49
rail_width_mm: 52
rail_end_mm: 93
latch_x_mm: 38
latch_width_mm: 24
contact_offsets_mm: [-12, -5.5, 0, 5.5, 12]
release_width_mm: 41
gauge_width_mm: 36
capacity_ah: 4
model_code: DCB182
shell: grip rubber
accent: yellow
```

## Expected result

One external reference body assembled from coloured millimetre segments.

## Parameters

- case_variant (string, default ribbed, choices ['ribbed', 'full_badge', 'compact_xr', 'mid_xr', 'powerstack', 'powerstack_mid', 'powerstack_large', 'flexvolt']) Select the side grip case or yellow shoulder with a broad badge.
- compact_artwork (string, default modern, choices ['modern', 'classic', 'legacy']) Compact side marking layout.
- case_upper_finish (string, default ) Compact upper case finish; defaults to accent.
- gauge_present (boolean, default True) Model a gauge, or an unmarked rear housing.
- flex_vent_count (integer, default 0, min 0, max 12) Number of visible lower side vent slots in the FLEXVOLT shell.
- gauge_end (string, default rear, choices ['rear', 'front']) End carrying the charge indicator; front is the thumb release end.
- slide_shell (string, default ) Finish for the slide housing; defaults to shell.
- slide_control (string, default ) Finish for the latch and release; defaults to accent.
- terminal_finish (string, default ) Finish for visible terminal dividers; defaults to dark inset.
- gauge_housing (string, default ) Gauge housing finish; defaults to shell.
- gauge_face (string, default ) Gauge face finish; defaults to accent.
- capacity_decimals (integer, default 1, min 0, max 1) Decimal places in the side capacity marking.
- length_mm (number, mm, required, min 105, max 150) Release end to rear of gauge housing.
- width_mm (number, mm, required, min 60, max 100) Across the outer side bumpers.
- height_mm (number, mm, required, min 43, max 105) From feet to release crown.
- shoulder_mm (number, mm, required, min 24, max 85) Height to the case shoulder below the slide.
- rail_width_mm (number, mm, required, min 45, max 58) Estimated external width of the upper guide flange.
- rail_end_mm (number, mm, required, min 82, max 105) Release-end datum to terminal end of slide.
- latch_x_mm (number, mm, required, min 32, max 45) Centre of the moving yellow catch from the release end.
- latch_width_mm (number, mm, required, min 18, max 30) Approximate catch width across the pack.
- contact_offsets_mm (array, required) Ordered visible slot centre offsets in mm about the centreline.
- release_width_mm (number, mm, required, min 32, max 44) Width of the thumb paddle.
- gauge_width_mm (number, mm, required, min 30, max 42) Width of the three-window indicator insert.
- capacity_ah (number, Ah, required, min 1, max 15) Nominal capacity in Ah at 18 V.
- capacity_54v_ah (number, Ah, default 0, min 0, max 5) FLEXVOLT capacity in Ah at 54 V; zero means derive from the 18 V rating.
- model_code (string, required) Short DCB code on the underside identification plaque.
- shell (string, default grip rubber) Tool palette finish for the shell.
- accent (string, default yellow) Tool palette finish for the moulded controls and badge.

## Selection

```json
{"fields": {"model_kind": ["battery_pack"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Use the slide module for the XR release, guides and five visible terminal openings. Keep case length and width independent of the interface. The side guards and ribs set the external width. The bezel at the gauge and front paddle set length. The release crown sets height.

The example checks one watertight volume, individual surface bounds, a YAML round trip and the indicator, terminal and screw counts. A synthetic second case exercises clip reuse without establishing the dimensions of a second model. The gallery preview omits small markings. Use Blender for the two readable badges and underside. The contact details are visual approximations. See [battery ingestion](../../../BATTERY_GUIDE.md).

## Local dependencies

- [`helper/three_d/battery_pack/flexvolt.py`](../../../helper/three_d/battery_pack/flexvolt.py)
- [`helper/three_d/battery_pack/powerstack_mid.py`](../../../helper/three_d/battery_pack/powerstack_mid.py)
- [`helper/three_d/battery_pack/powerstack.py`](../../../helper/three_d/battery_pack/powerstack.py)
- [`helper/three_d/battery_pack/mid_xr.py`](../../../helper/three_d/battery_pack/mid_xr.py)
- [`helper/three_d/battery_pack/compact.py`](../../../helper/three_d/battery_pack/compact.py)
- [`helper/three_d/battery_pack/compact_classic.py`](../../../helper/three_d/battery_pack/compact_classic.py)
- [`helper/three_d/battery_pack/compact_legacy.py`](../../../helper/three_d/battery_pack/compact_legacy.py)
- [`helper/three_d/battery_pack/full_badge.py`](../../../helper/three_d/battery_pack/full_badge.py)
- [`helper/three_d/battery_pack/slide.py`](../../../helper/three_d/battery_pack/slide.py)
- [`helper/three_d/battery_pack/markings.py`](../../../helper/three_d/battery_pack/markings.py)
- [`helper/three_d/cordless_driver/lettering.py`](../../../helper/three_d/cordless_driver/lettering.py)
- [`helper/three_d/cordless_driver/single_light.py`](../../../helper/three_d/cordless_driver/single_light.py)
- [`helper/three_d/cordless_driver/working.py`](../../../helper/three_d/cordless_driver/working.py)
- [`helper/three_d/primitives.py`](../../../helper/three_d/primitives.py)
- [`helper/three_d/preview.py`](../../../helper/three_d/preview.py)
- [`helper/dimension/projection.py`](../../../helper/dimension/projection.py)
- [`working_photo_tools.py`](../../../working_photo_tools.py)
- [`tool_model.py`](../../../tool_model.py)
- [`helper/material/tool_palette.yaml`](../../../helper/material/tool_palette.yaml)
- [`helper/material/settings.py`](../../../helper/material/settings.py)
- [`helper/blender/pipeline.py`](../../../helper/blender/pipeline.py)
