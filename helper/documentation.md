# OOMP tools helpers

40 helpers · 9 categories · 40 verified · 60 records

[Open gallery](documentation.html) · [Agent guide](AGENTS.md) · [Machine index](documentation.json)

[Coverage by category](coverage.md) · [Authoring instructions](AGENTS.md)

[Project guide](../BUILD.md)

Search with `python action_helper.py search keyword` or trace a record with `python action_helper.py explain --part ID`. Read the matching reference before editing.

## blender

- [blender/exploded](blender/exploded/reference.md) · [`helper/blender/exploded/working.py`](blender/exploded/working.py) · Verified · 0 matches · Separate assembly instances along their declared explode_mm offsets.
- [blender/printed](blender/printed/reference.md) · [`helper/blender/printed/working.py`](blender/printed/working.py) · Verified · 0 matches · Show a printed STL on a transparent background.
- [blender/studio](blender/studio/reference.md) · [`helper/blender/studio/working.py`](blender/studio/working.py) · Verified · 38 matches · Show the assembled model with a floor shadow.
- [blender/top](blender/top/reference.md) · [`helper/blender/top/working.py`](blender/top/working.py) · Verified · 0 matches · Compare footprints from directly above.

## clearance

- [clearance/holder_profile](clearance/holder_profile/reference.md) · [`helper/clearance/holder_profile/working.py`](clearance/holder_profile/working.py) · Verified · 31 matches · Draw the separate pocket for a tool with an external model.

## dimension

- [dimension/battery_pack](dimension/battery_pack/reference.md) · [`helper/dimension/battery_pack/working.py`](dimension/battery_pack/working.py) · Verified · 14 matches · Draw the side, post or slide and end details of a cordless pack.
- [dimension/cordless_driver](dimension/cordless_driver/reference.md) · [`helper/dimension/cordless_driver/working.py`](dimension/cordless_driver/working.py) · Verified · 5 matches · Separate axial length and overall span on a drill, impact driver or glue gun.
- [dimension/tool_orthographic](dimension/tool_orthographic/reference.md) · [`helper/dimension/tool_orthographic/working.py`](dimension/tool_orthographic/working.py) · Verified · 39 matches · Show plan, side and end views of a resolved tool or clearance.
- [dimension/trim_router](dimension/trim_router/reference.md) · [`helper/dimension/trim_router/working.py`](dimension/trim_router/working.py) · Verified · 1 matches · Separate the measured plate and shoe surfaces from the external silhouette.

## label

- [label/drawer](label/drawer/reference.md) · [`helper/label/drawer/working.py`](label/drawer/working.py) · Verified · 59 matches · Print a drawer label at 38.1 × 25.4 mm or 76.2 × 50.8 mm with BIP39 and MD5-6.
- [label/generic](label/generic/reference.md) · [`helper/label/generic/working.py`](label/generic/working.py) · Verified · 1 matches · Create a one-line identification label.

## material

- [material/plastic](material/plastic/reference.md) · [`helper/material/plastic/working.py`](material/plastic/working.py) · Verified · 0 matches · Set the colour and finish of a moulded plastic surface in Blender or glTF.
- [material/printed_pla](material/printed_pla/reference.md) · [`helper/material/printed_pla/working.py`](material/printed_pla/working.py) · Verified · 0 matches · Set the colour and finish of a printed pla surface in Blender or glTF.
- [material/rubber](material/rubber/reference.md) · [`helper/material/rubber/working.py`](material/rubber/working.py) · Verified · 0 matches · Set the colour and finish of a rubber grip surface in Blender or glTF.
- [material/steel](material/steel/reference.md) · [`helper/material/steel/working.py`](material/steel/working.py) · Verified · 0 matches · Set the colour and finish of a brushed steel surface in Blender or glTF.

## measurement

- [measurement/trim_router](measurement/trim_router/reference.md) · [`helper/measurement/trim_router/working.py`](measurement/trim_router/working.py) · Verified · 1 matches · Record missing measurements on a bare trim router.

## outline

- [outline/tool_outline](outline/tool_outline/reference.md) · [`helper/outline/tool_outline/working.py`](outline/tool_outline/working.py) · Verified · 59 matches · Plot the plan silhouette at 1:1 with a 2 mm margin.

## photo

- [photo/measurement_overlay](photo/measurement_overlay/reference.md) · [`helper/photo/measurement_overlay/working.py`](photo/measurement_overlay/working.py) · Verified · 4 matches · Map a silhouette to the original image using the recorded landmarks.

## three_d

- [three_d/battery_pack](three_d/battery_pack/reference.md) · [`helper/three_d/battery_pack/working.py`](three_d/battery_pack/working.py) · Verified · 12 matches · Model the two-tier XR case, clip, release, indicator, label panels and base.
- [three_d/bounding_box](three_d/bounding_box/reference.md) · [`helper/three_d/bounding_box/working.py`](three_d/bounding_box/working.py) · Verified · 2 matches · Build the bounding box from the supplied dimensions.
- [three_d/caliper](three_d/caliper/reference.md) · [`helper/three_d/caliper/working.py`](three_d/caliper/working.py) · Verified · 1 matches · Build the caliper from the supplied dimensions.
- [three_d/coloured_disc](three_d/coloured_disc/reference.md) · [`helper/three_d/coloured_disc/working.py`](three_d/coloured_disc/working.py) · Verified · 2 matches · Build the disc with coloured face from the supplied dimensions.
- [three_d/combination_spanner](three_d/combination_spanner/reference.md) · [`helper/three_d/combination_spanner/working.py`](three_d/combination_spanner/working.py) · Verified · 4 matches · Build the ring and open spanner from the supplied dimensions.
- [three_d/cordless_driver](three_d/cordless_driver/reference.md) · [`helper/three_d/cordless_driver/working.py`](three_d/cordless_driver/working.py) · Verified · 4 matches · Build a bare pistol-grip tool using the shared shoe, grip and motor with a selectable nose.
- [three_d/disc](three_d/disc/reference.md) · [`helper/three_d/disc/working.py`](three_d/disc/working.py) · Verified · 0 matches · Build the plain disc from the supplied dimensions.
- [three_d/double_ended_bit](three_d/double_ended_bit/reference.md) · [`helper/three_d/double_ended_bit/working.py`](three_d/double_ended_bit/working.py) · Verified · 1 matches · Build the double-ended bit from the supplied dimensions.
- [three_d/glue_gun](three_d/glue_gun/reference.md) · [`helper/three_d/glue_gun/working.py`](three_d/glue_gun/working.py) · Verified · 1 matches · Draw a fixed glue gun with a top feed window and post socket.
- [three_d/hex_key](three_d/hex_key/reference.md) · [`helper/three_d/hex_key/working.py`](three_d/hex_key/working.py) · Verified · 6 matches · Build the l-shaped hex key from the supplied dimensions.
- [three_d/holder_envelope](three_d/holder_envelope/reference.md) · [`helper/three_d/holder_envelope/working.py`](three_d/holder_envelope/working.py) · Verified · 8 matches · Use the source pocket as a clearance reference when the physical shape is unknown.
- [three_d/long_driver_bit](three_d/long_driver_bit/reference.md) · [`helper/three_d/long_driver_bit/working.py`](three_d/long_driver_bit/working.py) · Verified · 1 matches · Build the long driver bit from the supplied dimensions.
- [three_d/marker](three_d/marker/reference.md) · [`helper/three_d/marker/working.py`](three_d/marker/working.py) · Verified · 2 matches · Build the marker pen from the supplied dimensions.
- [three_d/one_plus_battery](three_d/one_plus_battery/reference.md) · [`helper/three_d/one_plus_battery/working.py`](three_d/one_plus_battery/working.py) · Verified · 2 matches · Model the single and double row cases with a keyed post and twin catches.
- [three_d/open_spanner](three_d/open_spanner/reference.md) · [`helper/three_d/open_spanner/working.py`](three_d/open_spanner/working.py) · Verified · 1 matches · Build the open spanner from the supplied dimensions.
- [three_d/photo_reference](three_d/photo_reference/reference.md) · [`helper/three_d/photo_reference/working.py`](three_d/photo_reference/working.py) · Verified · 4 matches · Convert editable image landmarks into material-labelled solids using the reference length.
- [three_d/picquic_sixpac](three_d/picquic_sixpac/reference.md) · [`helper/three_d/picquic_sixpac/working.py`](three_d/picquic_sixpac/working.py) · Verified · 1 matches · Build the picquic multi-driver from the supplied dimensions.
- [three_d/pritt_stick](three_d/pritt_stick/reference.md) · [`helper/three_d/pritt_stick/working.py`](three_d/pritt_stick/working.py) · Verified · 1 matches · Build the glue stick from the supplied dimensions.
- [three_d/screwdriver](three_d/screwdriver/reference.md) · [`helper/three_d/screwdriver/working.py`](three_d/screwdriver/working.py) · Verified · 3 matches · Build the precision hex screwdriver from the supplied dimensions.
- [three_d/stepped_body](three_d/stepped_body/reference.md) · [`helper/three_d/stepped_body/working.py`](three_d/stepped_body/working.py) · Verified · 1 matches · Build the stepped cylindrical body from the supplied dimensions.
- [three_d/tape_measure](three_d/tape_measure/reference.md) · [`helper/three_d/tape_measure/working.py`](three_d/tape_measure/working.py) · Verified · 1 matches · Build the tape measure from the supplied dimensions.
- [three_d/trim_router](three_d/trim_router/reference.md) · [`helper/three_d/trim_router/working.py`](three_d/trim_router/working.py) · Verified · 1 matches · Model the vertical trim router with its clear sole, wraparound pad and empty slide.
