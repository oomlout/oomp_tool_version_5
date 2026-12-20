# Building the OOMP tool catalogue

Run `python action_make_all.py` from this checkout. Use `python working.py` for the local catalogue without native SolidCraft or gallery regeneration. To rebuild one tool, use an OOMP ID substring, for example `python working.py --filter teeny_turner`. The source snapshot and original documents are included, so ordinary builds work offline.

## Cordless tools and batteries

Edit the [individual YAML definitions](config/part_details/README.md) or use Add Item in the [browser](webserver/README.md). Run `python action_make_all.py --filter dewalt` to rebuild the XR group, including the third-party router. For just the packs use `--filter tool_battery_pack`. The [cordless index](parts/CORDLESS_TOOL_TAXONOMY.md) explains the platform, series and capacity fields.

Keep an individual pack separate from its retail kit. Keep `capacity_18v_ah` under `specifications` and include `capacity_54v_ah` for FLEXVOLT. Add Item derives the capacity token for the ID. When writing YAML by hand, set the corresponding `taxonomy_5` token too. Keep the product and manual links under `sources`.

Use `model_kind: catalogue` for records awaiting measurements. The pipeline still writes both YAML stages, documents and navigation. To add measured geometry later, set the part's `model_kind`, `parameters` and `model_note` in its declaration and rebuild. Only assign a holder once a corresponding layout exists.

## Setup

Use Python 3.11 or later. Install the packages in [requirements.txt](requirements.txt) and put the sibling `oomlout_oomp_version_5` checkout on `PYTHONPATH` for `oomp` and `oomp_populate_helper`. Run the following commands in PowerShell from this folder.

```powershell
python -m pip install -r requirements.txt
$env:PYTHONPATH = "$(Resolve-Path ../oomlout_oomp_version_5);$env:PYTHONPATH"
python working.py
```

## Build order

| Stage | Input and output |
| --- | --- |
| `working_oomp_populate.py` | Combines config definitions, holder membership, legacy identities and geometry recipes into `parts_source/<id>/working.yaml`. The active IDs are in `parts_source/catalogue.txt`. |
| `working_oomp.py` | Resolves each ID with OOMP, applies local overrides, and writes canonical YAML and source documents under `parts/<id>/`. |
| `working_scad.py` | Reads canonical geometry and writes `three_d_model/working.scad`, `working.stl` and `working.glb`. STL and OpenSCAD use millimetres with Z up. glTF uses metres with Y up. |
| `working_printed_pieces.py` | Publishes explicitly configured physical pieces after mesh export. Reference models have no printed pieces by default. |
| `working_svg.py` | Selects views, A4 sheets, outlines, clearance drawings, photo overlays and labels through the local registry. |
| `working_blender.py` | With `--render-blender`, renders the supported coloured meshes. |
| `working_action.py` | Builds part pages, the catalogue, taxonomy navigation and the reverse holder index. |
| `working_contact_sheets.py` | Make All runs this during the documentation stage. It collects existing drawings and renders into a linked book in `output/pdf/`. Install Poppler on PATH for PNG copies of the overview pages. |

Use `--filter` to limit a part build. The global indexes include every active tool with a built part page. Run `python working_contact_sheets.py` to refresh the whole book from available files without invoking CAD or Blender. Each thumbnail links to the tool's comparison page. The contact sheets use reduced previews. For scale printing, use the original SVGs in the part folder.

`python action_make_scad_no_stl.py` writes the editable CAD source without exporting meshes. OpenSCAD can be used separately to inspect or render a source file. The standard build uses Manifold for mesh generation.

## Editing a tool

Run `python working.py --filter tool_side_cutters_110 --render-blender` for a photographed tool or `python working.py --filter tool_wrench_m10 --render-blender` for a dimensioned spanner. Run `python working_blender.py` to render all supported studio models. Blender produces two PNG views and an editable scene. Each photo model also has a measurement sheet and an outline registered to the original image. [Measurements and photo capture notes](parts/PHOTO_MODELS.md) · [Holder modelling queue](https://github.com/oomlout/oomlout_oobb_part_holder_tool_version_5/tree/main/presentation/tool-model-handoff)

Edit the [part definition](config/part_details/README.md). [The stapler](config/part_details/tool_stapler_draper_8692/working.yaml) is the simplest measured example. Select a model with `model_kind` and a matching `helpers.three_d` ID. Keep dimensions under `parameters`. The resolver takes declared inputs from top-level fields, parameters, then explicit CAD overrides. A supplied `oobb_details.segments` bypasses model generation. Use `run_scad: false` to suppress SCAD and exchange files.

## Choose drawings and labels

The [helper gallery](helper/documentation.md) contains examples, source links and verification status. `helpers` chooses one implementation per category. `drawing_outputs` selects which outputs to publish. Each drawing reads the same resolved geometry as the mesh exporter.

| Switch | Published file | Purpose |
| --- | --- | --- |
| `standalone` | `working.svg` | Original orthographic layout. The end view has its own scale. |
| `a4` | `working_a4.svg` | Three projections at one scale. Print landscape at 100% and check the 50 mm bar. |
| `outline` | `outline.svg` | Full-size top projection, including openings, with a 2 mm margin. |
| `holder_profile` | `holder_profile.svg` | Separate pocket dimensions for tools with holder geometry. |
| `label` | `label_drawer.svg` or `label.svg` | Use `label/drawer` with `label_details.size: 3x2` or `1_5x1`, or choose `label/generic`. |
| `photo` | `photo_overlay.svg` and `measurements.md` | Overlay and calibration for a photo-traced tool. |

Use `print_title` for a short A4 title. The drawer label takes a heading, package, primary text and up to three detail lines. Print shortcuts A4 and L32 select the sheet and the 3 × 2 inch label. Disabled outputs with matching previous build receipts move to `build/drawings/<id>/disabled/`. Modified or unrecognised files stay in place.

## Maintain the helpers

The shared framework came from project_base `11756bb`. Run `python -m helper._framework.sync ../oomp_tool_version_5` from the sibling project_base folder to compare portable files. Review before applying. The tool catalogue adapter, A4 style, labels, helper implementations, web integration and build scripts stay project-owned. Shared drawing assets live under `helper/dimension`. A4 and labels share `oomp_labels.py` and the local word list.

```powershell
python action_helper.py explain --part tool_stapler_draper_8692
python action_helper.py examples --changed
python action_helper.py test --changed
python action_make_all.py
python action_helper.py docs --check
python -m pytest -q tests webserver/tests helper
```

Make All refreshes the gallery after a successful build. The helper tests refresh verification receipts separately. See [authoring instructions](helper/AGENTS.md) for adding a helper. Geometry actions return millimetre segments. Keep Python defaults at the start of routines and use multiline dictionaries.

## Holder links and local overrides

[Populate](working_oomp_populate.py) assigns tool quantities per layout. The paired glue-stick holder takes one glue stick and one craft knife. The two layered bit holders each have 15 places. The mixed stand accepts two M10 wrenches and the first five sizes of the six-key metric set. Each of these shares a tool record with the single-tool layouts. The two 13 × 137 mm marker records retain the branded and generic identities used by their source projects.

Existing `parts/<id>/working_manual.yaml` files remain supported as local overrides. Use the source definition for permanent edits. The browser writes titles, notes and selected outputs directly to config. Handwritten text placed outside the generated comments in a README also survives regeneration.

## Taxonomy and sourcing

Declare identities directly with numbered fields in `config/part_details/<id>/working.yaml`. Populate fills unused levels with empty strings. The shared OOMP helper joins the nonempty values in numeric order to produce the ID. The profile lookup `key` and archived evidence lookup `legacy_id` are separate from the current taxonomy. Preserve existing IDs when splitting a family into levels.

| Level | Meaning | Stanley example |
| --- | --- | --- |
| `taxonomy_1` | Catalogue root | `tool` |
| `taxonomy_2` | Family | `pliers` |
| `taxonomy_3` | Subtype | `locking` |
| `taxonomy_4` | Further variant or series | |
| `taxonomy_5` | Nominal size or dimensions | `180_mm_length` |
| `taxonomy_6` | Colour where part of the identity | |
| `taxonomy_7` | Distinguishing feature or style | `straight_jaw` |
| `taxonomy_8` to `taxonomy_13` | Additional refinements if needed | |
| `taxonomy_14` | Manufacturer | `stanley` |
| `taxonomy_15` | Manufacturer part number | `fmht0_75467` |

The navigation tree groups tools by the first four levels. Every part page shows its populated levels. Keep distributors' own part numbers and original source fields in the supporting evidence. For a box model, give `parameters.dimensions_mm` in X, Y, Z order and record the provenance of the dimensions. Run the full catalogue build after moving branches so every affected page and index is regenerated.

The local [holder snapshot](source_file/tool_references/holder_v5.yaml) contains each layout's source ID and the original clearance primitives. [Legacy OOMP evidence](source_file/tool_references/legacy.yaml) records the identity, archived supplier fields and available CorelDRAW outlines. Wera and Mitutoyo PDFs, the OLFA photograph and the Wera datasheet product images are in [tool references](source_file/tool_references/), with source URLs on the relevant tool pages. Each holder thumbnail comes from that layout's `3dpr_presentation.png`. Links labelled “holder files” open the original part page when the holder checkout sits beside this repository.

To refresh the two local snapshots and holder previews, run `python import_tool_references.py` with the holder v5 and messy OOMP checkouts beside this repository. Then run the full build. Manufacturer documents can be refreshed from the URLs in the tool declarations. For the inherited layout and group definitions, see the [v4 tool recipes](https://github.com/oomlout/oomlout_oobb_version_4/blob/41f5386997faef4473c959dfb8c929864d7bf697/oobb_get_items_base_old.py), [v4 mixed and combined holder recipes](https://github.com/oomlout/oomlout_oobb_version_4/blob/41f5386997faef4473c959dfb8c929864d7bf697/oobb_get_items_oobb_old.py) and [vertical holder recipes](https://github.com/oomlout/oomlout_oobb_part_tool_holder_vertical/blob/93a962a09e0c275c3cfa62187182ac3203bde1b2/scad.py).

