# Adding a cordless drill or impact driver

Use this guide for one bare tool at a time. The [DCF787 definition](config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/working.yaml), [model review](parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/review.png) and [three photo pairs](parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/comparison.png) show the intended result. The goal is a recognisable, dimensionally traceable reference. A holder still needs clearance measurements on the actual tool.

## Starter brief for Terra

> In oomp_tool_version_5, read AGENTS.md, helper/AGENTS.md, BUILD.md and DRILL_DRIVER_GUIDE.md. Work on **[maker, model, Type, market]** only. Find the existing part before adding one. Use **[archive or folder]** and **[caliper readings with datums]**. Request missing views in one message and keep working on identification and evidence. Research the exact revision. Record sources, conflicts, scale calculations and unverified dimensions beside the editable definition. Reuse the closest validated body and interface. If the shape differs, add a tested reusable profile. Use the normal populate and Make All stages. Inspect the actual geometry, drawings, five Blender views, comparison and contact sheet. Report discrepancies and checks, show the comparison and link individual files for review. Keep unmeasured fit provisional and leave other tools alone.

> Before calling the model complete, show what changed from the starting profile. Use every photographic view, including later uploads. Check the position of the casing joint, trigger and both ends of the shoe against the photos. Check each measured surface in the generated geometry. Revise visible mismatches, render again and give a short before/after comparison. A missing height reading need not delay work on a visible selector, lamp, grip or battery recess. State which details remain provisional.

### What a finished pass looks like

1. **Identify.** Match the plate and Type, establish the tool state and reconcile sources. Preserve dated or superseded evidence with a clear current decision.
2. **Fit.** Compare the starting profile with the actual tool. Record the landmark table in section 3. Correct the head sections, grip and shoe before adding markings.
3. **Detail.** Account for every view using the checklist in section 5. Model the distinguishing visible features. If a feature is unclear, say what is missing and what would resolve it.
4. **Verify.** Rebuild and inspect the actual meshes, renders and sheets. Report shape fidelity separately from dimensional checks and physical fit. A successful export establishes that the recipe runs.

See the [DCD778 first-pass review](config/part_details/tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778/measurements.md) for a case where all three headline numbers looked right and several visible features still needed work.

## 1. Request the evidence

Copy this request, dropping anything already supplied.

> Please send original, uncropped photos of the bare tool with battery, bit and accessories removed. Show the entire tool from the label side, opposite side, straight down the drive from the front, and straight at the rear. A top and underside shot would help with the rails. Please include the model and Type plate, lamp, trigger, selector, clip mount and any sticking-out tabs. You can cover the serial number. Tell me if the clip was left on, or if the chuck jaws are sticking out.
>
> Please measure in millimetres across the widest part of the rear motor housing, across the outside of the empty battery mount, and vertically from the flat bottom of the mount to the highest point. If possible, also measure from the rear motor face to the end of the drive along its axis. Tell me where the calipers touched. If holder fit matters, please include the shoe length and any rear projection, trigger clearance and grip width and depth at a marked height.

- Minimum useful set for a comparison is one true side, one front and one back, plus a known length. The second side resolves asymmetry. Add a separate assembled shot and pack ID if the tool will be stored with a battery.
- Stand it upright on a level board. Use even light, a contrasting background, a steady camera and some distance. Centre the lens on the tool, keep the sensor parallel to the face and step back before zooming. A ruler alongside the tool in the **same plane** is much more useful than one on the bench behind it. For the end views line the camera up with the drive. Include every tip, tab and foot edge.
- For a drill, record chuck position, collar setting, jaw projection, gearbox switch and hammer marking. For an impact, document hex or square drive, release sleeve, light count and positions, rear screw pattern and speed selector. Photograph a changed configuration separately.
- If a hand covers the grip, request a hands-free side view with the body supported outside its outline. Mark the obscured section unknown and use the opposite side for the visible edges. Request one photo of the caliper contact points if a width could refer to the cap, barrel or rubber ribs.
- Revisit the evidence list when new files arrive. Match each original to its face, orientation, visible features and blind spots. Update the active checklist in `measurement_basis.check` so it only asks for unresolved readings. Distinguish a confirmed plate from a guessed kit suffix.
- Extra measurements for a holder include drive-axis height, motor width at the contact station, shoulder and collar diameters, nose length, minimum trigger gap, undercut depths, and rail spacing, lips and latch positions from a common edge. A battery width and an empty shoe width are separate readings.
- Inventory archive entries by name and size. Extract only the appropriate originals, retain file names, verify bytes, orientation and actual pixel dimensions. Check for private metadata or unrelated material before external publication. Keep originals untouched. Record a display rotation if needed and confirm its effect in the final sheet.

## 2. Identify the tool before borrowing dimensions

Search the local catalogue first. Check the existing source model, helpers, materials and IDs in [the cordless index](parts/CORDLESS_TOOL_TAXONOMY.md). Inspect the original plate at full resolution. Transcribe maker, model, Type, voltage and the units beside speed and impacts. Distinguish a kit suffix, region and battery size from a change to the actual body.

```powershell
rg -i "dcf787|dcf85m|dcd778" config/part_details -g working.yaml
python action_helper.py search cordless
python action_helper.py example three_d/cordless_driver
python action_helper.py example dimension/cordless_driver
```

Replace the codes in these worked search queries with the plate code, retail suffix, market and revision. Try the local manufacturer's domain, then a second region and searchable service manuals. Use image search to locate possible views and verify the product page behind each one.

| Question | DCF787 searches |
| --- | --- |
| Which body and what length? | `DEWALT DCF787N-XJ 137mm length width height 18V body only impact driver DCF787 mm width dimensions 60 200` |
| Does the manufacturer agree? | `DCF787 type 1 site:dewalt.ie 137 170 Nm 6.35` |
| Which speeds and interface? | `site:service.dewalt.co.uk DCF787 type 1 "2800" "3200" 6.35 170` |
| Where are the light and housing joints? | `DCF787 Type 1 exploded drawing parts motor housing led light dewalt 18v` |
| Is the height credible? | `"DCF787N" "height" 200 mm width body 137 DeWalt size length impact driver 196 mm UK` |
| What does the missing face look like? | `DeWalt DCF787N UK tool only side view yellow DCF787` |

Begin with the model alone. Add numbers only to cross-check candidates. For a drill substitute `keyless chuck torque collar hammer drill overall length`. Also try `filetype:pdf`, `spare parts`, `type 1`, `body only`, `bare unit` and the actual regional SKU. A search snippet or a similar-looking US 20 V tool is a lead. Inspect the drawing, table headers, legend, variant and units at the destination. Exploded parts drawings indicate what belongs together but generally lack a usable scale.

### How to settle conflicting numbers

1. Use the workshop plate for identity and measured datums for this specimen. Prefer photos of the actual tool for shape, colours, side-specific markings and lamp count.
2. Match the Type and region in the official manual. Confirm nominal drive and technical data, then check the manufacturer's bare-tool listing for dimensions. Record a URL, title, page or figure and one specific `supports` line per source. If a kit page is the only evidence, state which facts transfer.
3. Use distributors and other regions as cross-checks. Reject package dimensions, attached-battery heights, unlabelled axes and inconsistent revisions. Save the conflict and the decision. Never average different datums. If scale is unresolved, keep a catalogue entry and a measurement checklist.
4. Keep estimates separate from readings in `measurement_basis`, `model_note`, the drawing and the review. Leave unknown tolerance null. A precise CAD number expresses a modelling choice and gives no measurement tolerance.

For the DCF787 the label reads Type 1 and 18 V. The [UK manual, Fig. A and technical table](https://service.dewalt.co.uk/i/DEWALT/GLOBALBOM/GB/DCF787/1/Instruction_Manual/EN/NA648332_DCF787_T1_GB_XE.pdf#page=3) and plate distinguish 2,800 rpm from 3,200 impacts/min. The drive is 6.35 mm hex. [DeWalt Ireland](https://www.dewalt.ie/en-ie/product/dcf787n-xj/18v-xr-brushless-impact-driver-tool-only) provides the 137 mm length. [DeWalt Asia](https://asia.dewalt.global/product/dcf787n-xj/18v-xr-brushless-impact-driver-bare-unit) corroborates length but the listed 90 mm height has no plausible upright datum and its speed field conflicts with the plate. [B&Q](https://www.diy.com/departments/dewalt-18v-xr-brushless-cordless-impact-driver-bare-tool-dcf787n-xj/5054905240967_BQ.prd) gives 134 × 190 × 60 mm without the measuring points. The owner measured **57.5 mm across the motor and 67 mm across the empty base**. The DCF85M's 63 and 77 mm readings belong to a different tool.

## 3. Turn photos into an editable measurement record

Use an image viewer with pixel coordinates. Record the original size, orientation, preview scale and landmarks. Coordinates run right and down from the upper left. In a true side photo with the nose pointing right, mark the motor back, end of the drive, axis centre, top and underside. For a tilted tool, project onto the line of the drive and its perpendicular. A rotated image cannot correct perspective. If circles appear as strong ellipses or a lot of the top is visible, request a straighter shot.

**DCF787 example.** The side photo `PXL_20261220_164903180.jpg` is 2268 × 4032. Coordinates below are from a 756 × 1344 preview. Rear `PXL_20261220_164859390.jpg` shows the two-line cap and heel lug. Front `PXL_20261220_164907603.jpg` confirms one lamp below the drive. These are three independent views.

| Landmark on the side | Calculation in preview pixels | Decision |
| --- | --- | --- |
| Rear to drive face | `652 − 149 = 503` | Use `503 / 137 = 3.67 px/mm` as the side scale |
| Complete height | `(1045 − 323) × 137 / 503 = 196.65 mm` | Estimate 197 mm, pending a physical height |
| Battery mount | `(497 − 170) / 3.67` | About 89 mm long, starts about 6 mm ahead of the motor back |
| Alloy case | `(440 − 149) / 3.67` and `(564 − 440) / 3.67` | Joint near 79 mm, model at 80 mm, case roughly 34 mm long |
| Drive centre and trigger | Axis at row 434, trigger rows 590–681 | Check the axis near 166 mm above the base and trigger around 99–124 mm |
| Grip at row 800 | Edges 221 and 365 | About 39 mm deep at 67 mm above the base. Check the profile across several rows |

Derive fore/aft stations from `(x − rear_x) / pixels_per_mm` and heights from `(base_y − y) / pixels_per_mm`. To estimate sensitivity, move each landmark by two pixels and repeat. That only tests picking error. A tilted camera, a distant ruler and a near protrusion can dominate it. Recalibrate front and rear separately at the measured cross section. If both widths cannot be reproduced in the same photograph, keep the two caliper values and check camera angle. Never stretch a render to make it fit.

### Check the landmarks before committing to a profile

Use one row per feature. Save the original filename, displayed size, picked points and calculation in `measurement_basis` or the adjacent `measurements.md`. Keep the inputs needed to reproduce an estimate in the YAML. Include the current CAD value, which named component supplies it, and what changed after inspection.

| Feature | Photo evidence | Initial CAD | Decision and recheck |
| --- | --- | --- | --- |
| DCD778 yellow shell end | Both sides and top suggest 81–85 mm from the rear | Yellow gear case ends at 103 mm, black collar starts at 102 mm | First pass still open. Move the visible material transition and check all three views again. |
| Next tool | Filename, coordinates, approximate station or uncertainty | Named surface and position | Change made, new value and remaining discrepancy |

For a nearly horizontal axis, let `R`, `N` and `P` be the rear, nose and feature x coordinates. Compare `(P − R) / (N − R)` against the same fraction on the side render. This works with either nose direction. For a tilted view project onto the axis with `dot(P − R, N − R) / dot(N − R, N − R)` using 2D pixel vectors. Multiply by the measured head length only for a rough station in mm. Use the metal face in the same chuck state at both ends of the comparison. Redo the anchors for each photo. Never divide by the width of the crop.

Check the motor joint, collar boundaries, chuck sleeve, trigger edge, heel, toe and grip at two visible heights. Check the vertical position of the drive axis relative to the shoe. Inspect both sides and top independently. When two views place an edge consistently on the same side of the CAD edge beyond the picking uncertainty, investigate that region. When they disagree, check perspective, hidden edges and accessories before changing parameters. Show uncertainties as a range of observations. A guessed rail clearance cannot be justified by matching a silhouette.

## 4. Declare one part

Work in [config/part_details](config/part_details/README.md). The folder name is the nonempty numbered taxonomy tokens joined with underscores. For an XR impact use `taxonomy_1: tool`, `taxonomy_2: impact_driver`, `taxonomy_4: 18_volt_dewalt_xr`, `taxonomy_14: dewalt` and `taxonomy_15: dcf787`. The resulting ID is `tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787`. For a combi drill use `drill` and `taxonomy_3: hammer` if confirmed. Keep other platforms distinct even at the same voltage.

- Find a matching definition first. Preserve an existing key and legacy ID. For a new identity omit `legacy_id`, use a unique key or the generated ID, and quote numeric tokens. Keep battery, charger and kit references separate. Leave `holder_required: false` until a layout exists.
- Record `title`, `print_title`, `model_label`, `source_model`, `identification_status`, `battery_platforms`, `specifications`, `note` and `sources`. Cordless populate writes the nominal length into the specifications mapping. Record the Type, chuck or across-flats size, torque and speeds with units. Keep conflicting or unknown specs out of the values. Retain the reasoning under `supports`.
- Set `model_kind: cordless_driver` once a reference geometry is justified. Record assumptions and excluded items under `model_note`. Set the two width fields in `measurement_basis` only when they are caliper readings. The A4 helper uses the presence of both to state that they were measured. Use separate estimate keys otherwise. Set `dimension_note` to explain estimated dimensions.
- Store original `.jpg` files beside `working.yaml`. The materialisation stage also accepts `.png`, `.webp`, `.pdf` and `.md`. Keep original file extensions in the configuration. Check support before using `.jpeg` or a phone-specific format. Name the review `measurements.md` and additional research `research_<model>.md` so the part README links them automatically. Link older `research.md` files and extra views from the review. Reserve `README.md` for the generator. Do not duplicate a file declared in `sources`. Check for a pre-existing `parts/<id>/working_manual.yaml` override before diagnosing a stale value.
- Read the complete [DCF787 YAML](config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/working.yaml) for syntax. Replace the evidence, source filenames, measurements, colour choices, code, review text and camera orientation together. Review every inherited field.

## 5. Choose the geometry and establish the datums

| Reference | What to reuse | What must be checked again |
| --- | --- | --- |
| [DCD778](config/part_details/tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778/working.yaml) | `standard` with `chuck`, torque collar, index band, keyless chuck | Type 2 and three owner readings are recorded. The generic profile, shoe and grip remain provisional. |
| [DCF85M](config/part_details/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/working.yaml) | `compact` with `hex`, short case, four rear screws, three lights | The cap, colours and edition markings are specific to this example. |
| [DCF787](helper/three_d/cordless_driver/single_light.py) | `single_light` with `hex`, round vented cover, one low lamp, open foot, separate plate faces | Type, station positions, switch, rails, nose and markings. Some locations are based on a 197 mm tall body. |

Use [the parameter schema](helper/three_d/cordless_driver/helper.yaml) and [shared builders](helper/three_d/cordless_driver/working.py). The CAD model lies on its side. Negative X is up, positive Y runs from the rear towards the bit and Z spans the tool. X = 0 is the shoe underside, Y = 0 is the motor back datum and Z = 0 is the centre plane. SCAD and STL coordinates are in mm. The GLB uses metres and a Y-up convention. Compare world bounds after accounting for that conversion.

| Parameter | Meaning and current limits in mm |
| --- | --- |
| `body_length_mm` | Motor back to drive face, 90–260. The projected span can include a heel behind the motor. |
| `motor_end_mm` | Start of alloy/gear case, 49–145. Leave at least 97 for a chuck, 30 for single-light hex or 24 for the other hex noses. |
| `height_mm` | Underside to highest point, 180–230. Nominal axis height is height minus half the motor diameter. The single-light profile deducts another 2 for the crown. |
| `head_diameter_mm` | Rear width, 52–70. A circular cap approximates the measured section. Check the cap and widest surrounding mouldings separately. |
| `width_mm` | Empty base outside width, 54–86. On the DCF787 the outer foot surround carries the measurement. The recessed yellow bridge is narrower. |
| `shoe_length_mm` | Approximate front-to-back extent, 85–120. Inspect the lug and edges after building. |
| `grip_shift_mm` and `rear_overhang_mm` | Shift −5 to 42, overhang 0–15. Shoe reference Y = shift minus overhang. An actual rear extension increases overall span. |
| `drive_mm` | Hex across flats or maximum chuck opening, 4–16. The recess is a visual marking. |
| `grip_profile` | Increasing rows of `[reference height, rear Y, front Y, thickness across Z]`. Include rows bracketing every rib from 39 through 96. |

The grip loft maps reference height `h` to `33 + (h − 33) × (height_mm − 131) / 69` and adds the grip shift to both fore/aft edges. To insert a measured station at height `H` use `h = 33 + (H − 33) × 69 / (height_mm − 131)`, then subtract the shift from each measured Y edge. Use a side photo for fore/aft edges and a calibrated end view or calipers for thickness. Check the joins to the foot and shoulder. Changing the head height alone can move trim out of the rubber.

Build the large shapes first. Compare length, axis, silhouette and grip rake before vents or text. Then add the seams, collar, lamp, trigger, switch, fasteners and heel. Use `housing`, `accent` and `badge_finish` from the [tool palette](helper/material/tool_palette.yaml) and [shared palette](helper/material/palette.yaml). Enable `badge` only for appropriate markings. Verify `plate_code` against [the available glyphs](helper/three_d/cordless_driver/lettering.py). Omit uncertain text and avoid inventing serials or certification marks. The current single-light markings include DeWalt and 18 V. Adapt them if these facts change.

If no profile fits, keep the common loft, nose and drawing helpers. Add a named profile module in `helper/three_d/cordless_driver` for the new group of shapes. Put editable `**kwargs` defaults at the top of routines. Start a named list, append one multiline dictionary per component or use `Body.add`, and use stable descriptive names. Use ordinary lists for exported coordinates. Register the profile choice and dependencies in the helper schema and dependent helpers. Add a small local example and tests for dimensions, orientation, counts and YAML round-tripping. Follow [helper authoring](helper/AGENTS.md). Never generate a second, hand-edited model inside the output folder.

### Decide what to share by looking at each face

Start with a plain render of the existing helper and compare it with every supplied angle. Write one observation, one CAD finding and one decision for each view. An example of a useful caption is “The photo shows an open yellow shoe. The current render has a solid black foot. Add the side lips and heel lug.” A caption about a hand or missing ruler alone leaves the modelling decision unclear.

| View | Inspect before accepting the borrowed geometry |
| --- | --- |
| Branded side and plate side | Confirm which way the nose points. Check the ends of the housing, vent banks, shoulder, trigger gap, grip taper, overmould, clip and insert. Make separate face details where the real tool differs. Text colour and backing can swap between product families. |
| Front | Look for jaw depth, stepped metal rings, lamp position, trigger surround and the open end of the shoe. Chuck capacity describes the largest bit it accepts. Model the photographed jaw state separately. |
| Rear | Check the cap section, screw positions, paired vents, badge, grip centre line, flare and heel. Compare width at the actual caliper station. |
| Top | Locate the gear selector, raised surround, casing seam and scratches or reflections that could be mistaken for edges. Check the transition from housing to gear case to collar. A switch at the foot cannot stand in for a top switch. |
| Underside | Check which end opens, the colour and thickness of the lips, contact recess, projecting lug and clip boss. Draw the visible recess even when exact mating geometry is unknown. Leave functional rails and tolerances unverified. |

For a combi drill, trace the motor shell, gear case, mode and torque rings, fluted section, textured sleeve and metal nose in sequence. Identify which rings turn together from photos or a matching manual. Keep ambiguous boundaries provisional. Check what sets the **visible** station. In the generic recipe `motor_end_mm` moves the motor joint, while the collar start follows `body_length_mm − 95`. Adjusting the motor joint alone cannot fix a misplaced colour change.

Reuse by feature. A drill may share more of its rear cap, grip and hollow foot with an impact driver than with the generic drill. Compare [the DCF787 components](helper/three_d/cordless_driver/single_light.py) with the new photos. Extract a shared builder only where the shapes agree. Keep the new tool's measured values in its definition. If the old recipe forces a misplaced control, add a selectable component or profile, test both variants and check that the earlier tool still builds. Never import another model's markings or dimensions just to obtain its grip.

## 6. Make the side drawing readable

Select `three_d/cordless_driver`, `dimension/cordless_driver`, `outline/tool_outline`, `label/drawer` and `blender/studio` under `helpers`. Enable `standalone`, `a4`, `outline` and `label` under `drawing_outputs`. Leave `holder_profile` and `photo` false unless their separate workflows apply. The photo-trace workflow is independent of the workshop comparison. Use the stacked label footer and check that the code fits.

The [drawing helper](helper/dimension/cordless_driver/working.py) unions all solids for its perimeter and dimensions. For interior strokes, set `side_detail_patterns` on the part, alongside `parameters`. Choose names from the actual generated segment list. This abbreviated DCF787 selection illustrates the ordering.

```yaml
side_detail_patterns:
  - Curved trigger
  - Lower worklight
  - [Hammer case, Case skirt]
  - Hammer case insert
  - Nose bumper
  - Face plate
  - Rear louvre *
  - Reversing switch
  - Grip inlay 1
```

- Work from **back to front**. An empty list gives the perimeter only. One nested list joins a continuous casting. A wildcard groups the matching shapes. Unknown names fail so changes to the model cannot silently remove a feature.
- Use the photographed side. Check what each sign means in the builder. It can mean left/right, or above/below the axis. Include a single side of a mirrored inlay. Suppress reverse lettering, internal shells, redundant boundaries and tiny rib outlines. Inspect the trigger, collar and shoe at printed size.
- Shapely trims interior strokes against the perimeter and nearer selected layers. The default 0.58 mm spacing and 1.25 mm minimum stroke length are graphic choices in model coordinates. They never change the solid or the 1:1 outline. This is a curated elevation, so an unselected foreground piece cannot mask a selected rear feature. Change the layer list when a hidden line remains.
- Standalone panels scale independently. A4 uses one scale across all views. Confirm the 50 mm bar at actual print size. Head and overall both read 137 mm on the DCF787. The DCF85M reads 100 and 104 mm because its heel extends behind the motor.

## 7. Set up the views and review sheets

Use the [Blender guide](BLENDER.md) and a single `three_d_model/working.glb` object rotated `[0, 90, 0]`. Enable `run_blender` when the body is ready. The DCF787 recipe uses 1080 × 1080, 24 samples and 0.31 mm bevel. Keep the cardinal views transparent so the comparison can find the visible bounds. Use these camera positions as a starting point after rotation.

| Stem | Helper or studio eye | Check |
| --- | --- | --- |
| `render` | `blender/studio` with `[-1, 0.61, 0.33]`, margin 1.16 | Three-quarter view, lighting, materials, nose and grip |
| `render_side` | `[1, 0, 0.001]` | Plate side of the DCF787 with nose pointing right. Use `[-1, 0, 0.001]` for the other face. |
| `render_front` | `[0, 1, 0.001]` | Drive opening, light count, shoulder and foot |
| `render_rear` | `[0, -1, 0.001]` | Cap, vents, grip taper and heel projection |
| `render_top` | `blender/top` | Width changes, longitudinal alignment and switch position |

Use exactly five `review_sheet.views` entries, with these file stems and short captions. Set a subtitle, three `checks` referencing numeric parameter keys, and short `notes`. Review the actual page. The first slot is large and the other four are small. Keep labels off the footer. The shared presentation comes from [tool_presentation.py](tool_presentation.py), which loads the sibling OOBB Base manual layout or its local snapshot. Reuse its widths, colours, typography and footer for all summary sheets.

For each `workshop_views` entry, specify the original `file`, matching render `view`, `window` as `[left, top, right, bottom]` in **original pixels**, and a short `observation`. If the preview was reduced to one third, multiply its crop coordinates by three. Leave air around all protrusions. In `photo_comparison` set `order: [side, front, rear]` and add short `sections` for readings, scale and remaining uncertainty.

Each photo/render pair gets half of its column minus the gutter. In [working_review.py](working_review.py) a photo fits a 253 pt high window and its matching render fits 219 pt. Aim for the physical tool to occupy about 219/253 of the photo height when height-limited. For a wider side view use `column_widths_pt: [340, 220, 220]`. There must be three widths, each at least 180 pt and together at most page width minus 118 pt. Inspect all six images for clipping and inconsistent apparent size. Framing is a visual check. Each view has its own scale.

### Check the comparison itself

Keep the standard three pairs on the OOBB sheet. Review the remaining views locally, including the opposite face and underside. Use an extra inspection camera when a feature cannot be seen from the five published views. Keep the five review slots unchanged. Link the additional evidence from `measurements.md`.

Measure the same span in each half of the finished pair. Compare rear-to-nose pixel length on the side and housing width at the same section on each end. If one appears noticeably smaller, check the photo window, padding, empty space, hand and the render's transparent bounds. Adjust framing without stretching either image. Do the numerical comparison in the originals. On paper, check which way the nose points before comparing a rotated CAD view to a photograph.

## 8. Build and verify

Use PowerShell from the repository root with Python 3.11+, the sibling OOMP checkout and the local Blender executable available. See [setup](BUILD.md) for the full environment. Change the filter to the actual part. Use a single substring per command. Check that it matches only the intended tool.

```powershell
python -m pip install -r requirements.txt
$env:PYTHONPATH = "$(Resolve-Path ../oomlout_oomp_version_5);$env:PYTHONPATH"
$filter = "dcf787"
python working_oomp_populate.py --filter $filter
python working_oomp.py --filter $filter
python action_helper.py explain --part tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787
python action_make_all.py --filter $filter --render-blender
```

The first two commands isolate declaration and ID issues. Make All runs both again, then the CAD, drawing and publication stages. Check `parts_source/<id>/working.yaml` and `parts/<id>/working.yaml`, then inspect `three_d_model/working.scad`, `working.stl`, `working.glb`, `working.blend` and the five PNGs inside that folder. Inspect `working.svg`, `working_a4.svg`, `outline.svg`, `label_drawer.svg`, `review.png`, `comparison.png`, original photos and README in the part folder. Confirm the generated links in the root README and [catalogue PDF](output/pdf/tool_contact_sheets.pdf). Keep individual files available.

For drawing-only edits re-run Make All without `--render-blender` to reuse the images. After model, material or camera changes always rerender. A part without the native SolidCraft flag can report a skipped native step. Inspect the SCAD outputs independently. The review stage requires the complete view set and drawing, so check for stale sheets after an interrupted build.

When a helper changes, run the following, inspect its preview SVGs, fix any failures and regenerate the documentation. Keep test receipts generated by the framework.

```powershell
python action_helper.py examples --changed
python action_helper.py test --changed
python action_helper.py docs
python action_helper.py docs --check
$env:OOMP_BLENDER_TEST = "1"
python -m pytest -q -rs tests webserver/tests helper
```

This short check is specific to the DCF787. Replace the expected dimensions, camera names and component datums when testing another model. Run in Python from the repository root.

```python
from pathlib import Path
import numpy as np
import trimesh
import yaml
from PIL import Image

part = Path("parts/tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787")
model = part / "three_d_model"
record = yaml.safe_load((part / "working.yaml").read_text(encoding="utf-8"))
segments = record["oobb_details"]["segments"]
cap = next(item for item in segments if item["name"] == "Rear cap")
foot = next(item for item in segments if item["name"] == "Foot surround")
assert np.isclose(2 * cap["r2"], 57.5)
assert np.isclose(np.ptp([v[2] for v in foot["vertices"]]), 67)
mesh = trimesh.load_mesh(model / "working.stl")
assert mesh.is_volume and mesh.is_watertight
assert len(mesh.split(only_watertight=False)) == 1
np.testing.assert_allclose(mesh.extents, [197, 137, 67], atol=0.01)
scene = trimesh.load_scene(model / "working.glb")
np.testing.assert_allclose(scene.extents, [0.197, 0.067, 0.137], atol=0.00001)
for stem in record["review_sheet"]["views"]:
    with Image.open(model / (stem + ".png")) as image:
        assert image.size == (1080, 1080)
        image.verify()
```

### Test the new specimen explicitly

- Trace the same values from `config/part_details` through `parts_source` and `parts` to the actual segment bounds and the A4 labels. Check each datum individually. The maximum width of the whole mesh may belong to the foot. It cannot prove the housing width.
- For length, inspect the back face and the physical front face of the chuck or collet. Check what produces the extrema. A decorative disc, open jaws, screw or label can add length. In the reviewed DCD778 the metal ends at 196.8 mm and the painted opening reaches 197 mm. This small difference illustrates why the endpoint matters. If using overlaps to join solids, put the overlap inside the model.
- Inspect control placement by axis and location. Check for a switch above the motor and a light above the trigger when those are visible. A component named “Mode selector” somewhere in the file does not prove the top switch exists. Check an open foot from below.
- In [the publication test](tests/test_tool_catalogue.py), verify that the new family reaches the detailed checks. In the first DCD778 pass the general checks covered length and mesh volume, while the width, photo and sheet checks ran only for the two impact drivers. Include the new specimen and assert its own cap, foot, measured-length text, original photo bytes and review outputs. Test visible distinctions in the relevant helper example. Test both existing and new examples after extracting a shared builder.
- Inspect real Blender output separately. Placeholder images test sheet assembly only. If a view, lamp or opening is missing, return to the responsible helper, rebuild, and recheck the same view. Record a reason for any deferred item.

### Inspect the result like a second modeller

1. Compare the three photos at similar apparent height with the correct face showing. Start with the drive axis, rear cap, top, ground plane and heel. Then check the case seam, taper, trigger, grip rake and foot corners. Finally count lamps, slots, fasteners and markings. Document mismatches by view and keep unobserved features provisional.
2. If all points drift together, check crop and orientation. If the discrepancy grows from one end, revisit scale, perspective or axis. If only one feature is wrong, adjust its local geometry. Use the top and opposite face to detect trim bleeding through the grip. Make thin partial-depth inlays and verify both faces.
3. Reopen the exported Blender scene and verify its camera, materials and framing. Inspect the STL independently. A single connected CAD result can still export a degenerate mesh where bevels, screw pockets or coplanar ends touch. Adjust contact or overlap locally, regenerate, then check volume and connected components again.
4. If YAML contains `!!python/tuple`, convert coordinates to lists at the builder. If a Windows preview temporarily locks a GLB or PNG, the atomic writer retries briefly. Close a persistent preview and rebuild. Check timestamps and the log before trusting an older render.
5. Deliver the three photo pairs, five-view sheet, A4 sheet and model links with one sentence each on measured values, published values and remaining uncertainty. Ask for the specific next check that would improve the model. Do not call a holder fit verified until measured and physically tested.

**DCF787 handoff.** The photographs support the round vented cap, one low light, long alloy case, stepped profile, curved trigger and open heel. The plate face is simplified. The reverse branding, actual grip section, shoe underside, mating rails and detailed trigger clearance remain uncertain. The next most useful checks are a physical upright height, the opposite side and an underside shot with a scale.

## DCD778 Type 2 evidence note

The workshop plate confirms DCD778 Type 2. The owner measured 197 mm from the rear motor face to the chuck nose with jaws open and teeth excluded, versus 203 mm on a manufacturer product page and 209 mm in a data sheet with unspecified or different datums. Record the specimen reading and chuck position rather than averaging the sources. The owner also measured 56.5 mm across the motor and 66.5 mm across the empty battery mount. The [Type 2 GB/XE manual](https://service.dewalt.co.uk/i/DEWALT/GLOBALBOM/GB/DCD778M2T/2/Instruction_Manual/EN/NA485253_DCD777_DCD778_T2_GB_XE.pdf) is revision-specific. A near-side view must face the same direction as the workshop photograph in the comparison. The DCD778 generic profile remains illustrative pending dedicated geometry and measured height.
