# Calibrated photo traces

![Calibrated photo traces](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# three_d/photo_reference

Convert editable image landmarks into material-labelled solids using the reference length.

Avoid when the supplied dimensions or assumed clearances have not been checked for the intended use.

## Source files relative to the project root

- [`helper/three_d/photo_reference/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example three_d/photo_reference
python action_helper.py test three_d/photo_reference
python action_helper.py docs three_d/photo_reference
```

## Example input

```yaml
reference_length_mm: 130
scale_path_px:
- - 285
  - 256
- - 275.8
  - 212.6
- - 197.5
  - 22.5
axis_px:
- 0.08
- -1
traces:
- primitive: sheet
  name: Slotted arm with pierced jaw
  material: black oxide
  bottom_mm: 3
  depth_mm: 3
  points:
  - - 258.4
    - 252.6
  - - 251
    - 248
  - - 246
    - 241
  - - 245
    - 232
  - - 246.5
    - 226
  - - 251
    - 219
  - - 314
    - 132
  - - 320
    - 124
  - - 350
    - 139
  - - 340
    - 152
  - - 313
    - 190
  - - 283
    - 225
  - - 272
    - 230
  - - 265
    - 241
  - - 259.5
    - 242
  - - 261
    - 246
  holes:
  - - - 287
      - 188
    - - 313
      - 151
    - - 317
      - 148
    - - 321
      - 149
    - - 323
      - 152
    - - 322
      - 156
    - - 295
      - 193
    - - 291
      - 195
    - - 287
      - 194
    - - 285.8
      - 191
  - - - 254
      - 225
    - - 255
      - 222.8
    - - 258
      - 222
    - - 260
      - 224
    - - 259.8
      - 227
    - - 257
      - 228
    - - 254.5
      - 227
- primitive: sheet
  name: Straight arm and hooked jaw
  material: black oxide
  bottom_mm: 5.7
  depth_mm: 2.7
  points:
  - - 217
    - 129
  - - 243
    - 115
  - - 250
    - 126
  - - 297
    - 229
  - - 300
    - 238
  - - 300
    - 246
  - - 296
    - 251
  - - 286
    - 256
  - - 282
    - 251
  - - 282
    - 248
  - - 285
    - 245
  - - 279
    - 243
  - - 275
    - 228
  - - 263
    - 223
  - - 259
    - 217
- primitive: pin
  name: Pivot rim
  material: ground steel
  centre:
  - 275.8
  - 212.6
  diameter_mm: 10.2
  bottom_mm: 8.2
- primitive: pin
  name: Pivot centre
  material: black oxide
  centre:
  - 275.8
  - 212.6
  diameter_mm: 8.3
  bottom_mm: 9.0
- primitive: pin
  name: Adjuster head
  material: black oxide
  centre:
  - 305.8
  - 172.2
  diameter_mm: 8
  bottom_mm: 5.6
  depth_mm: 2.3
- primitive: stroke
  name: Adjuster screw slot
  material: dark inset
  bottom_mm: 7.7
  width_mm: 0.7
  depth_mm: 0.3
  path:
  - - 300
    - 174.6
  - - 311.5
    - 169.6
- primitive: pin
  name: Straight arm screw
  material: bright steel
  centre:
  - 233
  - 140
  diameter_mm: 5.7
  bottom_mm: 8.2
- primitive: pin
  name: Slotted arm screw
  material: bright steel
  centre:
  - 330
  - 148.5
  diameter_mm: 5.7
  bottom_mm: 5.8
- primitive: sleeve
  name: Left red grip
  material: red vinyl
  thickness_mm: 11
  stations:
  - - 231.5
    - 124.5
    - 30
  - - 227
    - 116
    - 32
  - - 219
    - 100
    - 32
  - - 210
    - 78
    - 31
  - - 203
    - 57
    - 30
  - - 200
    - 39
    - 30
  - - 199
    - 30.5
    - 26
  - - 198
    - 25
    - 18
  - - 197.5
    - 22.5
    - 4
- primitive: sleeve
  name: Right red grip
  material: red vinyl
  thickness_mm: 11
  stations:
  - - 334
    - 134.5
    - 31
  - - 342
    - 122
    - 32
  - - 353
    - 107
    - 32
  - - 365
    - 88
    - 31
  - - 374
    - 69
    - 31
  - - 380
    - 52
    - 30
  - - 382
    - 45
    - 25
  - - 382.5
    - 40.3
    - 16
  - - 382.5
    - 38.7
    - 3
```

## Expected result

Millimetre segments for SCAD, mesh export and projection.

## Parameters

- reference_length_mm (number, mm, required, min 0.001) Reference length.
- scale_path_px (array, required) Scale path px.
- axis_px (array, required) Axis px.
- traces (array, required) Traces.

## Selection

```json
{"fields": {"model_kind": ["photo_reference"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

# Calibrated photo traces

Convert editable image landmarks into material-labelled solids using the reference length.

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
