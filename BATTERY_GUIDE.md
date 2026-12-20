# Adding a cordless battery pack

## Single pack brief for Terra

> Ingest one battery, **MODEL**, in this repository. Start from its existing OOMP entry. Read AGENTS.md, this guide and the DCB182 example. Assume there is no physical sample. Find and inspect online images yourself, including the top slide, release, gauge and underside. Identify the exact family and case revision as far as the evidence allows. Record product and image links, conflicting dimensions and assumptions. Reuse verified features of the XR slide where they match. Fit the case and markings to this pack. Run the filtered populate, OOMP, CAD, drawing, Blender and documentation pipeline. Inspect every view against its source, correct discrepancies, and return the review sheet, comparison where possible, evidence and outstanding measurements. Stop after this one model for review.

Replace MODEL with the **bare model code**. For a request covering multiple packs, use the [batch procedure](#batch-procedure) instead of the single pack stopping point. The [DCB184 declaration](config/part_details/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/working.yaml) and [review](parts/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/review.png) demonstrate online research and a second shell. Read the [DCB184 review notes](#dcb184-review-notes) before inheriting dimensions.

Start with the [DCB182 declaration](config/part_details/tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/working.yaml), [evidence and worked measurements](config/part_details/tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/measurements.md), [comparison](parts/tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/comparison.png) and [review](parts/tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/review.png). Use the [build instructions](BUILD.md), [driver guide](DRILL_DRIVER_GUIDE.md) and [Blender guide](BLENDER.md) for shared procedures. Battery axes, end names and comparison layout differ from the drivers.

## Batch procedure

Work through the requested IDs one by one. Finish and inspect the first pack of a family before extending its helpers to another. Continue through the agreed list without waiting for a response between packs. Read current YAML on resuming. Skip completed work only after verifying its files, sources and current helper output.

| Family | Existing bare codes in suggested build order | First decisions |
| --- | --- | --- |
| Standard XR | DCB183 (2 Ah), DCB181 (1.5 Ah), DCB185 (1.3 Ah), DCB187 (3 Ah) | Establish a compact profile from the references. Verify the body tier, gauge presence, badge shape and release for each. Check the 3 Ah independently. |
| POWERSTACK | DCBP034 (1.7 Ah), DCBP318 (3.5 Ah), DCBP518 (5 Ah) | Establish the side and base contours, overmould, rail setback and series lettering. Inspect each size. Compare the 5 Ah silhouette against DCB184 to catch accidental substitution. |
| FLEXVOLT | DCB546 (6 / 2 Ah), DCB547 (9 / 3 Ah), DCB548 (12 / 4 Ah) | Find unobstructed slide and base views. Distinguish any transport cover. Verify 18 V and 54 V labels, tier seams, vents, supports and height separately. |

All ten now have models, drawings and studio views. See the [completed batch](BATTERY_BATCH_PROGRESS.md) and [twelve-pack comparison](output/pdf/battery_all.pdf). Preserve the DCB182 and DCB184 as regression cases. Exclude the DCB1104-GB charger and unrelated tools. Use the full ID filter for each build. The broad `tool_battery_pack` filter includes both references.

1. Before editing shared code, save baseline segment data and review images for both completed packs outside the publication folders. Check existing uncommitted work. Make a progress table with one row per requested ID covering sources, chosen shell, estimated parameters, build, visual review and remaining issues.
2. For each pack perform sections 1–6. Start from its own declaration. Keep editable fields and notes with that part. Maintain one named profile per actual geometry difference and avoid model-number branches in the pipeline. Add an explicit helper choice if more than one helper could match.
3. If a source is weak, try alternate markets and technical sheets. Use a defensible provisional envelope with uncertainties where possible. Record any genuinely blocked pack and continue with the others. Revisit blocked rows after the family pass. A text entry or box alone does not count as completed CAD.
4. After a shared edit check both original packs and all earlier affected siblings. Compare regenerated named segments, materials, dimensions, images and annotations with the baselines. Explain intentional differences and resolve unexpected ones. Keep the published references unchanged for a batch limited to the ten new packs.
5. At handover include a linked row per ID with the dimensions, confidence, review, evidence and exceptions. Show each family together using the shared OOBB Base sheet styles. Label independently fitted tiles or use a common physical scale for size comparisons. Wire any new summary output into Make All and keep every part's individual files.

## 1. Identify the individual pack

Read the [cordless index](parts/CORDLESS_TOOL_TAXONOMY.md) and the current `config/part_details/<oomp-id>/working.yaml` before creating anything. Preserve the existing ID, key, platform and sourcing history. A retail twin pack or bundle is evidence about the individual battery only if the component code matches.

- Keep `tool / battery / pack` at levels 1–3, platform at 4, capacity token at 5, series where present at 7 and manufacturer and bare model at 14 and 15. Keep e.g. `DCB184-XJ` under `source_model`. A Type number describes a revision. Record it only if readable or reliably documented.
- Distinguish 4 **Ah** capacity from a charger's 4 **A** output. Preserve `specifications.capacity_18v_ah` and the extra 54 V value for FLEXVOLT. Check nominal V × Ah against the plate Wh at the same voltage. Retain and explain a discrepancy rather than rewriting the evidence.
- Split standard XR, compact, POWERSTACK and FLEXVOLT before looking for a shell. The DCB184 and DCBP518 are both 5 Ah. Capacity alone identifies neither case. A similar US 20V MAX photograph can suggest a feature but needs independent confirmation for a UK 18 V variant.
- Do not inherit DCB182 Type 2, 72 Wh, source photographs, camera windows, plate text or confidence status. Keep the owner’s DCB182 as a separate part.

## 2. Find the references

**Online by default.** The owner has the DCB182 only. Do not wait for more workshop photos. Use web and image search. Open the product page and the large image, check both and record what is actually visible. Use the manufacturer's regional listings, technical sheets and service diagrams first. Check distributors for additional angles and independent photos of the labelled specimen for revision clues. Multiple stores serving one publicity image count as one view.

Example searches, substituting the new bare code and retail suffix throughout:

```text
site:dewalt.co.uk "DCB184-XJ" battery
"DCB184" "product length" "product width" "height" mm -charger
"DCB184" 18V XR datasheet filetype:pdf
"DCB184" "TYPE" underside label 90Wh genuine
"DCB184" battery top view slide rails terminals latch
"DCB184" battery rear fuel gauge LED button
"DCB184" release button end side profile 5.0Ah
"DCB184" Akku Unterseite Ladestandsanzeige
"DCB184" accu achterkant onderkant
```

1. Collect the two sides, top, base, yellow release end and gauge end. Use a three-quarter view to settle depth and overlaps. Check repeated images for reversed lettering, a substituted capacity, attached adaptors or transport covers, kit photos, aftermarket replacements and different generations.
2. Group images by side rib count, label shape and decimal format, parting line, latch pattern, screw pattern, contact openings and gauge. Pick a consistent specimen. Document which facts transfer from the other groups. Do not combine the nicest detail from each revision.
3. In `measurements.md` beside the declaration, log page URL, direct image URL, supplier, access date, model and Type evidence, view, visible landmarks, limitations and reuse rights. Add each data source under `sources` with `title`, `url` and a specific `supports`. Keep search terms and competing data in the note. Link the actual page or asset instead of a search result.
4. Preserve original files with permission to republish beside the YAML. Use simple unique .jpg, .png or .webp names. The OOMP step copies them unchanged. For other images retain the links and a written view-by-view audit. Avoid remote dependencies in the build. Never present a retailer's picture as an owner photograph or a generated render as evidence.
5. If only one angle exists, finish the supported drawings and record the blind spots. If no defensible scale exists, keep the catalogue record and a measurement request. Do not manufacture a dimensioned reference from capacity or packaging.

### When a specimen does become available

> Please photograph the pack off the tool, resting flat. Include both long sides, the top rails, underside with readable plate, the yellow release end and the gauge end. Add an oblique view of the rail undercut. Centre the camera square to each face, step back to reduce perspective and include a ruler in the same plane. Keep the entire pack in frame. Please give the maximum length from release to gauge, width over the outer ribs, height from the feet to the highest point and height to the shoulder below the slide. A close view of the caliper jaws helps identify the surfaces.

Additional useful readings are the outer flange width, width between channels, flange thickness, slide end and latch centre from the release, latch width and travel, and skid depth. Keep a record of the surfaces touched, including any rubber projections. Use a detached, unmodified pack and external surfaces only.

## 3. Set a scale and locate features

| Datum | Convention |
| --- | --- |
| X | Zero at the extreme release end, positive towards the fuel gauge. |
| Y | Across the case, zero at its centre. In the ordinary side camera the viewer is at negative Y. |
| Z | Zero on the supporting feet. Shoulder is the broad case under the slide. Crown is the highest point at rest. |
| Length, width, height | Full external envelope including proud ribs, bezel, buttons and feet. Record any difference in the manufacturer's measuring convention. |

Separate physical readings with identified surfaces, published nominal values, photo-derived estimates, inherited estimates and unknowns. Reject package, tool-with-battery and shipping sizes. Compare multiple figures using width/length and height/length. Keep a coherent source set when equally plausible and list alternatives. Unknown tolerance stays null.

For a square side image, pick release x0, gauge x1, base y0 and feature x,y. Use **X = L × (x − x0) / (x1 − x0)**, which also handles a reversed view. If the view is near orthographic, **Z ≈ L × (y0 − y) / |x1 − x0|**. Check against a separate height anchor. In plan, use the outside width in that image to estimate feature width. Estimate paired slot offsets from their centreline, then check against an end view. The nearer rail plane appears larger than the floor plane. Do not transfer pixels/mm between shots.

Record original or preview resolution, landmarks, orientation and residuals under `measurement_basis` and explain the conversion in `measurements.md`. On the DCB182, 473 × 280 side pixels support both 115 × 68 and 110 × 65 mm. The plan implies a narrower width than the chosen 80 mm. A good outline match alone cannot resolve this. Prioritise those readings for a future check.

## 4. Build the pack as editable modules

Use [helper authoring](helper/AGENTS.md). Inspect [the case helper](helper/three_d/battery_pack/reference.md), [shared slide](helper/three_d/battery_pack/slide.py), [markings](helper/three_d/battery_pack/markings.py) and [drawing helper](helper/dimension/battery_pack/reference.md). Set `model_kind: battery_pack` only for a supported body. Use explicit helper selections as in the example. Keep the editable parameters in the declaration and any new helper defaults at the top of its `**kwargs` routine. Start named lists empty and append one verbose, multiline dictionary at a time. Register shared files under `dependencies` and add a small example and tests for each new helper.

| Module | Good starting point | Recheck on every pack |
| --- | --- | --- |
| Slide | Call `add_slide(pack, **kwargs)` using the release end, shoulder and centreline. Keep absolute millimetres. | Flange overhang, rail stops, latch centre and width, slot spacing, paddle and top height. Look for transport cap or a different interface. |
| Case | Separate shell, seam, guards, label recess and deck. | Size, tier count, corner radii, seam height, rubber bumpers, vents, rib count and which end has the ribs. |
| Gauge and base | Reuse end-plane panels and the underside text routine. | Location and count of windows, icon orientation, screw positions, skid pattern, relief and plate direction. |
| Labels | Reuse glyphs. Build each face independently. | Voltage, chemistry, exact capacity format, colour bands and series. Keep type and regulatory evidence in the original photo. |

These are **DCB182 starting estimates only** for the relevant portion of `parameters`. Supply the remaining fields from the new pack.

```yaml
parameters:
  rail_width_mm: 52
  rail_end_mm: 93
  latch_x_mm: 38
  latch_width_mm: 24
  contact_offsets_mm: [-12, -5.5, 0, 5.5, 12]
  release_width_mm: 41
```

The current slide uses a 2 mm step above the shoulder and a flange top 5.6 mm below the crown. It expects 16–24 mm from shoulder to crown, five spaced slot offsets and room at the sides and rear. The slots are exterior cues only. Changing case height should move the slide with the shoulder if the same slide is supported. Never scale the complete pack to fit a different capacity. If the nose overhang changes, establish a new slide origin. Check `helper.yaml` for bounds and test the resulting intersections.

### Check the helper before reusing it

The current `ribbed` and [`full_badge`](helper/three_d/battery_pack/full_badge.py) variants both assume three gauge windows, the same underside pattern and 18 V XR legends. Select `slide_shell`, `slide_control`, `terminal_finish`, `gauge_housing`, `gauge_face` and `capacity_decimals` deliberately. The dark gauge face also changes the housing profile in the current implementation. Keep colour and geometry independently selectable when the new pack requires it. The synthetic 117 × 78 mm example only tests slide independence.

- Check [input bounds and supported shell profiles](helper/three_d/battery_pack/helper.yaml) against the proposed dimensions **before** making a family. Compact XR, POWERSTACK and FLEXVOLT now have their own profiles. Determine which ribs, feet, shell radii, badge margins and deck offsets will fail on a thinner, shorter or taller case. Introduce tested profiles where needed. Never change the reported size to satisfy the validator.
- Preflight every printed character. The DCBP034 run added `P` and `K` for POWERSTACK. The DCB548 provides a two-digit capacity example. Check both face orientations, the badge, base, drawer label and README. Never hide an unsupported character or round away a fractional rating.
- Preserve both FLEXVOLT ratings and units. Check that 18 × 12 and 54 × 4 both give 216 Wh for the DCB548. That calculation checks consistency. Reproduce only legends the reference supports. Give the series, gauge and underside their own options if the standard XR defaults would invent details.
- List new files in the dependencies of every consuming helper. Check the [dimension helper](helper/dimension/battery_pack/helper.yaml) too, since its example may invoke geometry directly. Add a true example of each new profile, exercise the smallest and largest supported cases and retain the shared slide tests.

## 5. Draw and compare

- Use `dimension/battery_pack` for the three-panel drawing and A4 sheet. Select visible surfaces using `detail_patterns` for side, top, gauge and release. Order the major faces before the pads, ribs and controls. Use the shared projected boundary and clipped seams. Check for hidden lines through the badge, back ribs showing through the face and accidental double outlines. Refer to the full solid for dimensions.
- Enable standalone, A4, outline and drawer label. Keep `drawing_outputs.photo: false` for these multi-view comparisons. That switch controls the separate photo trace. Only enable a holder profile with evidence of the actual pocket.
- Keep the pack upright in Blender. Use `render` for the studio hero. The seven-camera recipe also provides `render_side` (−Y), `render_opposite` (+Y), `render_front` (−X, release), `render_rear` (+X, gauge), `render_top` and `render_bottom`. For the underside use the transparent top helper with negative Z so the floor is absent and the light reaches the face. Check orientation visually. The plan drawing has release left, the reference top camera has release right.
- Use the existing OOBB Base page, palette, caption and footer routines through `working_review.py`. Choose exactly five named review views including the hero, three dimension fields, short notes and the standalone SVG. Do not hard-code a second page theme.
- For three to five wide pairs use `photo_comparison.layout: landscape`. For web images set `photo_comparison.reference_label: Published product photographs`. The historical `workshop_views` field maps each key to `file`, matching `view`, `window` in original pixels [left, top, right, bottom] and a short `observation`. List the keys in `photo_comparison.order` and add short `sections` covering identity, scale and guesses. Verify the crop includes the feet and crown. Use the remaining views in the written audit. If there are fewer than three publishable pairs, omit the comparison configuration and link the available sources alongside corresponding renders in the notes.
- Inspect the hero, both sides and ends, top and bottom at full size. Compare the seam, crown, leading/trailing edges, shadow gaps, terminal openings, thumb ridges, window count and screw pattern. Check both badges read correctly, the LED state agrees with the sample and text does not float. Fix the source and rebuild. Report remaining differences even when the sheet looks good.

### Evidence for online-only reviews

Use a browser to inspect the product gallery when an image search only returns titles. Match each photograph to the **closest camera** and say when the angles differ. Add a temporary matching oblique camera for inspection if the seven standard views hide the issue. Keep it outside the five review slots. If a missing angle is important, keep a named extra view through the normal Blender stage.

In `measurements.md` give each face its own row, including the release and underside. Include a direct source or gallery frame number, corresponding render, observed feature, model behaviour, correction and remaining uncertainty. If a view is missing, say which details were borrowed and from where. For link-only images this table is the comparison. Do not drop the audit because a photo sheet cannot be published. Keep all original source links and any licensed comparisons beside the definition.

When there is a suitable side view, record the pixel bounds for the pack, catch centre, terminal end, badge and seam. Compute at least two feature ratios using a common axis, compare them with CAD and record the residuals. Check another angle before changing a shared dimension. For oblique views with no reliable axis use qualitative comparisons and explain the missing scale. Document which estimate changed or why an inherited value survived. Acknowledge the difference between comparing two pictures and verifying a physical clearance.

## 6. Build and prove it

Run in PowerShell from the project root with the dependencies in [BUILD.md](BUILD.md). Change the target once. Confirm the filter selects exactly one definition.

```powershell
$env:PYTHONPATH = "$(Resolve-Path ../oomlout_oomp_version_5);$env:PYTHONPATH"
$model = "dcb183"  # Replace with the current target for each pass.
$part = @(Get-ChildItem config/part_details -Directory -Filter "*_$model")
if ($part.Count -ne 1) { throw "Expected exactly one pack" }
$id = $part[0].Name
python action_helper.py explain --part $id
python action_helper.py examples --changed
python action_helper.py test --changed
python action_helper.py docs
python action_helper.py docs --check
python action_make_all.py --filter $id --render-blender
$env:OOMP_BLENDER_TEST = "1"
python -m pytest -q -rs tests webserver/tests helper
```

Check exit codes after each command. Make All runs populate, materialises the OOMP part, writes the CAD and drawing outputs, invokes the requested Blender views and publishes sheets and indexes. Omitting `--render-blender` reuses images. Always rerender after geometry, material or camera changes. Inspect generated files individually, including the actual PDF page. Keep the relevant part-specific tests in [test_tool_catalogue.py](tests/test_tool_catalogue.py) current when promoting a catalogue-only entry.

A simple independent check of the published mesh, using the same PowerShell session:

```powershell
@'
import sys
from pathlib import Path
import numpy as np
import trimesh
import yaml
folder = Path("parts") / sys.argv[1]
part = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf8"))
p = part["parameters"]
size = np.array([p["length_mm"], p["width_mm"], p["height_mm"]])
model = folder / "three_d_model"
mesh = trimesh.load_mesh(model / "working.stl")
assert mesh.is_volume and len(mesh.split(only_watertight=False)) == 1
np.testing.assert_allclose(mesh.extents, size, atol=0.001)
scene = trimesh.load_scene(model / "working.glb")
np.testing.assert_allclose(scene.extents, size[[0, 2, 1]] / 1000, atol=0.00001)
print(mesh.extents, scene.extents)
'@ | python - $id
```

Verify the named parts that set the bounds as well. A stray letter or bolt can give a correct total for the wrong reason. Confirm the YAML at `parts_source/<id>` and `parts/<id>` carries the intended segments and references. Check the SCAD, STL, GLB and reopened Blender scene, seven PNGs, four SVGs, original assets, evidence, review sheet, comparison when available, catalogue PDF and README links. Rebuild from the declaration instead of patching generated files. Give the user the sheet, source links, key assumptions, outstanding physical checks and actual test results. No visual review certifies holder clearance, electrical function or latch travel.

### Regression checks for a batch

Run the mesh check above on **each** built ID. Check all seven rendered files open and show the intended pack and that the review was regenerated. A previous PNG on disk can conceal a skipped view. Inspect the standalone and actual A4 drawings at the final paper size. Check the projection patterns still match visible segment names, the stated scale, the dimension endpoints, clipped seams and the provenance wording. Check the physical width comes from the intended guards or ribs. Inspect the footprint in plan for narrow protrusions or a missing rear projection.

Extend [catalogue coverage](tests/test_tool_catalogue.py) with a named expected set for the promoted models. Share the publication checks for the group and retain specific assertions for each new profile. Check a family-specific visible feature, real declared input values, ratings and material placement as well as mesh bounds. Keep the catalogue-only assertions for outstanding entries and the charger. Exercise the sheet publisher with all configured cameras. Passing a synthetic mesh test cannot establish that a published sheet exists.

## DCB184 review notes

DeWalt's [DCB184-XJ listing](https://asia.dewalt.global/product/dcb184-xj/18v-xr-5ah-battery) explicitly states the same size as the 4 Ah pack and lists 115 x 80 x 68 mm. An older [catalogue](https://www.sjiindia.com/assets/Dewalt_Catalogue_P.pdf#page=7) gives 110 x 65 mm without enough datum information to reconcile them. Preserve the selected complete nominal set and document the conflict. Do not infer dimensions from nominal capacity.

The [online evidence](config/part_details/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/measurements.md) makes a good distinction between a retail code and an unknown Type. The model correctly uses a broad side panel, yellow upper shell and terminal dividers, dark release and dark gauge face. Reusing the slide independently of the shell was a good choice. The published STL is one volume and the glTF has the corresponding metre dimensions. The following checks catch discrepancies that those tests miss.

| Manufacturer view | What to compare in CAD | Lesson for subsequent packs |
| --- | --- | --- |
| [Side](https://asia.dewalt.global/ASIA/PRODUCT/IMAGES/HIRES/DCB184_2.jpg?resize=530x530) and [opposite](https://asia.dewalt.global/ASIA/PRODUCT/IMAGES/HIRES/DCB184_4.jpg?resize=530x530) | In the 530 px side frame the release and gauge lie near x 59 and 466. The catch centre is near 196 and the terminal end near 388. The photographed stations are approximately 33.7% and 80.8% of length. CAD gives 38/115 = 33.0% and 93/115 = 80.9%. | These estimates support retaining the stations. The badge appears about 82% of length on both photos, compared with the 99/115 ≈ 86% CAD plaque. Check the end margins and upper moulded lettering. The angled view cannot settle the millimetres. |
| [Release oblique](https://asia.dewalt.global/ASIA/PRODUCT/IMAGES/HIRES/DCB184_1.jpg?resize=530x530) | Compare the recessed thumb well with the flatter ribbed ramp in [the render](parts/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/three_d_model/render.png). The real front corners blend into the lower case. The CAD bumpers look like thin tabs when seen from above. | Inspect concavity, transitions, taper and shadow gaps. Decide whether the feature should be a recess, groove or proud rib before adding solids. |
| [Gauge oblique](https://asia.dewalt.global/ASIA/PRODUCT/IMAGES/HIRES/DCB184_3.jpg?resize=530x530) | The photograph shows a framed battery symbol, three windows, flanking guards and grooves below the gauge. The [rear render](parts/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/three_d_model/render_rear.png) simplifies the icon and lower relief. | Check the depth and position of the surround, the visibility of an unlit button, corner protection and the slot pattern. Three windows alone do not establish a match. |
| Underside | The four primary gallery pictures do not show the bottom. The [bottom render](parts/tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/three_d_model/render_bottom.png) shares the DCB182 skid and screw pattern. | Match a separate plate view to the chosen revision or report this inheritance explicitly. Keep calculated ratings distinct from copied plate data. |

**Check whether details survive the union.** The DCB184 recipe names five end guard ribs per side. Four on each side sit completely inside the corresponding outer bumper. Count exposed features after building. If the photograph shows a smooth face, remove redundant geometry in the relevant profile. If it shows grooves, cut them or model the surrounding relief. Avoid adding ridges just to satisfy a segment count.

Run this diagnostic from the project root with the same Python path as above. Change the feature and parent names for the current part. Zero remaining volume means the parent encloses that feature. A positive result still needs a camera check because another component may obscure it.

```python
from pathlib import Path
import yaml
from tool_model import solids

folder = next(Path("parts").glob("*_dcb184"))
part = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf8"))
segments = part["oobb_details"]["segments"]
by_name = {}
for segment, solid in zip(segments, solids(segments=segments), strict=True):
    by_name[segment["name"]] = solid
for side in (-1, 1):
    bumper = by_name[f"Outer bumper {side}"]
    for index in range(5):
        name = f"End guard rib {side} {index}"
        print(name, round((by_name[name] - bumper).volume(), 4), "mm³ outside bumper")
```

## Compact XR: DCB183 first pass

The [DCB183 product page](https://asia.dewalt.global/product/dcb183-xj/18v-xr-2ah-battery) lists 115 x 80 x 48 mm; other sources give different dimensions. Its low body and narrow three-part badge require a separate compact profile. Retain the XR slide dimensions independently and treat the 29 mm shoulder as an estimate.

A closed mesh and expected segment names did not prove that the compact side lettering was visible: the first render had its text buried in the side guard. Test that representative glyph solids extend beyond the guard on both sides, then inspect the coloured renders. A narrow separate width-setting sill also created thin visible end protrusions; use the lower shell for the width, frame the exposed badge ends with integrated guards, and check both end views. The thumb well, latch, underside and graphic proportions still require better evidence.

The DCB181 Type 1 [declaration](https://byggebasen.husa.is/catalogs/wcf/1641077/23/download#page=1) distinguishes no-gauge Type 1 from gauge-equipped Type 2. Its black case, yellow paddle and latch, and classic side artwork differ from the DCB183. Select `gauge_present` independently from colour and capacity; no-gauge drawings must say “rear end,” not “fuel gauge.” The release well and underside remain approximate.

DCB185 illustrates why compact packs still need individual artwork: the pictured voltage-first label and yellow frame differ from DCB181 even though the shallow shell is similar. The photographed Type and 80 mm width are not confirmed; do not turn a Type 1 modelling assumption into a measured fact.

The DCB187 manufacturer listing gives 132 x 84 x 57 mm, exceeding the former 130 mm helper length limit. A distinct tested `mid_xr` shell accepts this nominal set; the slide remains independent. Other listings conflict, and its gauge and underside are not yet supported by a matched view. Never truncate a published dimension to fit a helper bound.

### POWERSTACK compact lessons

The DCBP034 has a 65 mm published width and a pouch-cell casing with a yellow upper shell, dark middle and black overmould, rather than a scaled XR case. Check that the fixed slide flange fits the narrower envelope. The release well and individual gauge/underside details still need physical verification. Small coloured badge elements can disappear beneath end guards: check exposed volume and rendered views. Published envelope dimensions conflict, so retain source and datum uncertainty.

The DCBP318 uses a substantially deeper yellow upper shell than the 1.7 Ah pouch pack. Inspect casing and art independently; the first mid-size build buried all lettering in its lower shell. Check artwork against every overlapping shell component and rerender after changes. Current mid-size release recess and shoulder ribbing still require refinement.

The DCBP518 shares a slide and broad badge layout with the mid-size POWERSTACK but has a deeper ribbed dark lower casing. Its official regional listing and brochure differ in overall height; retain both rather than treating either as a measured datum. Current model simplifies the badge curve and thumb recess.

### FLEXVOLT lessons

The DCB546 reference places the gauge on the same end as the release, unlike the earlier XR reference. Set `gauge_end: front` and select that end in drawings and review views. FLEXVOLT has a taller dark shell, yellow slide, yellow-framed badge and red VOLT text. Preserve both 18 V and 54 V capacity values rather than treating the 18 V Ah value as a 54 V rating; 12 Ah requires two-digit layout. Its contact and release details remain unverified. Avoid coplanar and detached thin details, and check the actual union mesh after changes.

DCB547 lower vents need real openings in the outer surround with recessed backing, rather than dark raised patches. Check all generated geometry serializes as plain YAML lists. A continuous rear cap prevents inherited end ribs becoming accidental protrusions in the top view. Vent angles and actual counts are still uncertain.

DeWalt explicitly describes DCB548 as the same size as DCB547; shared casing is supported by both gallery images and specifications, with independent 12/4 Ah identification. Some photographs show a removable red transport cap: distinguish it from the battery. A UK structured field says 12 V despite the 18/54 V manual and overview, so use the corroborated dual-voltage specification. Family contact sheets use cropped orthographic side renders and a fixed length-based scale; they are approximate comparisons, not fit drawings.
