"""Generate the per-tool pages, taxonomy navigation and holder-to-tool index."""
from collections import defaultdict
from pathlib import Path

from tool_catalogue import ROOT, cli_options, read_yaml, records, write_file


START = "<!-- oomp-tools:start -->"
END = "<!-- oomp-tools:end -->"
HOLDER_PROJECT = "https://github.com/oomlout/oomlout_oobb_part_holder_tool_version_5"


def holder_readme(identifier):
    return f"{HOLDER_PROJECT}/blob/main/parts/{identifier}/README.md#assembly"


def update_page(path, lines):
    block = "\n".join([START, *lines, END]) + "\n"
    original = path.read_text(encoding="utf-8") if path.exists() else ""
    if START in original and END in original:
        head, rest = original.split(START, 1)
        _, tail = rest.split(END, 1)
        content = head + block.rstrip("\n") + tail
    elif START in original or END in original:
        raise ValueError(f"Incomplete generated section in {path}")
    else:
        content = original.rstrip() + ("\n\n" if original.strip() else "") + block
    write_file(path, content)


def model_label(part):
    if part["model_kind"] == "catalogue":
        return "Catalogue record"
    if part["model_kind"] == "box":
        dimensions = " × ".join(str(size) for size in part["parameters"]["dimensions_mm"])
        return f"Bounding box, {dimensions} mm"
    if part["model_kind"] == "holder_envelope":
        return "Holder clearance profile"
    if part["model_kind"] == "battery_pack":
        return "Battery pack reference"
    if part["model_kind"] == "photo_reference":
        return "Photo-based tool model"
    return "External tool reference"


FAMILY_ALIASES = {
    "pliers_needle_nose": ("tool", "pliers", "needle_nose"),
    "knife_craft": ("tool", "knife", "craft"),
    "knife_utility": ("tool", "knife", "utility"),
    "knife_utility_blade_disposal_can": ("tool", "knife", "utility", "blade_disposal_can"),
    "measure_caliper_digital": ("tool", "measure", "caliper", "digital"),
    "measure_tape_measure": ("tool", "measure", "tape_measure"),
    "screw_driver_multi_driver": ("tool", "screw_driver", "multi_driver"),
    "screw_driver_precision": ("tool", "screw_driver", "precision"),
    "screwdriver_bit": ("tool", "screwdriver", "bit"),
}


def taxonomy_branch(part):
    """Browse the root, family, subtype and variant. Dimensions stay on the tool page."""
    return tuple(part[f"taxonomy_{n}"] for n in range(1, 5) if part[f"taxonomy_{n}"])


def part_page(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    title = part["title"]
    branch = taxonomy_branch(part)
    links = ["[Tool catalogue](../../README.md)"]
    definition = f'config/part_details/{part["oomp_id"]}/working.yaml'
    if (folder.parents[1] / definition).is_file():
        links.append(f"[Edit source](../../{definition})")
    for depth, label in enumerate(branch, 1):
        path = "/".join(branch[:depth])
        links.append(f'[{label.replace("_", " ")}](../../navigation_oomp/{path}/)')
    lines = [f"# {title}", "", " / ".join(links), "", f'`{part["oomp_id"]}`',
             "", f'**{model_label(part)}.** {part["model_note"]}']
    if part.get("note"):
        lines.extend(["", part["note"]])
    evidence = part.get("measurement_basis", {})
    if evidence.get("landmarks") and evidence.get("datums"):
        lines.extend(["", "## Measurement notes", "", evidence["datums"], "",
                      evidence["landmarks"], ""])
        if evidence.get("length_conflict"):
            lines.extend([evidence["length_conflict"], ""])
        lines.extend([evidence["limitations"], ""])
    if (folder / "three_d_model/render.png").is_file():
        lines.extend(["", f"![Blender render of {title}](three_d_model/render.png)"])
    lines.extend(["", "<details><summary>OOMP taxonomy</summary>", "",
                  "| Level | Value |", "| --- | --- |"])
    for number in range(1, 16):
        field = f"taxonomy_{number}"
        if part[field]:
            lines.append(f"| `{field}` | `{part[field]}` |")
    lines.extend(["", "</details>"])
    files = {
        "Photograph and measurements": [
            ("Photo and CAD comparison", "comparison.png"),
            *[(f"{name.capitalize()} photograph", data["file"])
              for name, data in part.get("workshop_views", {}).items()],
            ("Workshop photograph", part.get("parameters", {}).get("photo", "")),
            ("Measurements and assumptions", "measurements.md"),
            ("Photo with model outline", "photo_overlay.svg"),
            *[(f"Identification research ({note.stem.removeprefix('research_')})", note.name)
              for note in sorted(folder.glob("research_*.md"))],
        ],
        ("Part record" if part["model_kind"] == "catalogue" else "Model files"): [
            ("OpenSCAD", "three_d_model/working.scad"),
            ("STL · mm", "three_d_model/working.stl"),
            ("glTF · metres", "three_d_model/working.glb"),
            ("Blender scene", "three_d_model/working.blend"),
            ("OOMP record", "working.yaml"),
        ],
        "Drawings and views": [
            ("Review sheet", "review.png"),
            ("Measurement worksheet", "measurement.svg"),
            ("Studio render", "three_d_model/render.png"),
            ("Top render", "three_d_model/render_top.png"),
            *[(name.replace("_", " ").capitalize(), f"three_d_model/{name}.png")
              for name in part.get("blender", {}).get("views", {})
              if name not in ("render", "render_top")],
            ("Dimension drawing", "working.svg"),
            ("Engineering sheet · A4", "working_a4.svg"),
            ("Plan outline · 1:1", "outline.svg"),
            ("Drawer label", "label_drawer.svg"),
            ("Simple label", "label.svg"),
            ("Holder clearance drawing", "holder_profile.svg"),
        ],
    }
    for heading, entries in files.items():
        links = [f"[{label}]({filename})" for label, filename in entries if (folder / filename).is_file()]
        if links:
            lines.extend(["", f"## {heading}", "", " · ".join(links)])
    if (folder / "measurement.svg").exists():
        lines.extend(["", "![Measurement worksheet](measurement.svg)"])
    if (folder / "comparison.png").exists():
        reference_label = part.get("photo_comparison", {}).get("reference_label", "Workshop photographs")
        lines.extend(["", f"![{reference_label} and matching CAD views](comparison.png)"])
    if (folder / "working.svg").exists():
        lines.extend(["", f"![Orthographic drawing of {title}](working.svg)"])
    if part["sources"] or part["distributors"]:
        lines.extend(["", "## Sourcing and documentation", ""])
    for source in part["sources"]:
        local = source.get("part_file", source.get("file"))
        links = [f'[{source["title"]}]({source["url"]})']
        if local:
            links.append(f"[Local copy]({local})")
        lines.append(f'- {source["supports"]} {" · ".join(links)}')
    for supplier in part["distributors"]:
        label = "Archived distributor reference" if supplier.get("source") == "Archived OOMP record" else "Distributor listing"
        lines.append(f'- {label} [{supplier["name"]} {supplier["part_number"]}]({supplier["url"]}).')
    for source in part["sources"]:
        photo = source.get("part_image", source.get("image", source.get("part_file", "")))
        if photo.endswith((".jpg", ".webp")):
            lines.extend(["", f'![{source["title"]} product image]({photo})'])
    if not part["holders"]:
        update_page(folder / "README.md", lines)
        return
    lines.extend(["", "## Holder layouts", "", "| Layout | Places for this tool |", "| --- | ---: |"])
    for holder in part["holders"]:
        identifier = holder["id"]
        name = identifier.removeprefix("oobb_part_holder_tool_").replace("_", " ")
        lines.append(f'| [{name}](../../HOLDERS.md#{identifier}) | {holder["quantity"]} |')
    guide = next((holder for holder in part["holders"] if
                  (folder.parents[1] / "source_file/tool_references/holders" / (holder["id"] + ".pdf")).is_file()), None)
    example = next((holder for holder in part["holders"] if "mixed_tools" not in holder["id"]), part["holders"][0])
    identifier = (guide or example)["id"]
    picture = f"../../source_file/tool_references/holders/{identifier}.jpg"
    preview = f"![Source holder CAD preview]({picture})"
    destination = f"../../HOLDERS.md#{identifier}"
    if guide:
        destination = holder_readme(identifier)
        preview = f"[{preview}]({destination})"
    lines.extend(["", preview, "", f'Holder preview from [OOBB part holder v5]({destination}).'])
    if guide:
        lines.extend(["", f"[Holder README and assembly instructions]({holder_readme(identifier)}) · [Print booklet (PDF)](../../source_file/tool_references/holders/{identifier}.pdf)"])
    update_page(folder / "README.md", lines)


def pack_capacity(part):
    return part.get("specifications", {}).get("capacity_18v_ah", 0)


def cordless_index(**kwargs):
    root = kwargs.get("root", ROOT)
    tools = kwargs["tools"]
    lines = [
        "# Cordless tools, batteries and chargers", "",
        "[Tool catalogue](../README.md) · [Populate declarations](../config/part_details/)", "",
        "Each tool body, removable battery and charger has its own OOMP record. "
        "Open a part for the exact model, taxonomy and source links.",
    ]
    groups = defaultdict(list)
    for part in tools:
        subtype = part["taxonomy_3"] if part["taxonomy_2"] == "battery" else "body"
        groups[subtype].append(part)
    for heading, subtype in (("Tool bodies", "body"), ("Battery packs", "pack"), ("Chargers", "charger")):
        group = groups[subtype]
        if not group:
            continue
        lines.extend(["", f"## {heading}", ""])
        if subtype == "pack":
            lines.extend(["Packs are ordered by capacity at 18 V. Each FLEXVOLT row includes the rating at 54 V for the same pack.", ""])
            if (root / "output/pdf/battery_all.png").is_file():
                lines.extend(["[![DeWalt packs at a common scale](../output/pdf/battery_all.png)](../output/pdf/battery_all.pdf)", ""])
            group.sort(key=pack_capacity)
        lines.extend(["| Part | Source model |", "| --- | --- |"])
        for part in group:
            directory = part["oomp_id"]
            model = part.get("source_model", part["model_label"])
            lines.append(f'| [{part["title"]}]({directory}/README.md) | {model} |')
    guide = root / "parts/CORDLESS_TOOL_TAXONOMY.md"
    if not guide.exists():
        notes = (ROOT / "source_file/catalogue" / guide.name).read_text(encoding="utf-8")
        write_file(guide, START + "\n" + END + "\n\n" + notes)
    update_page(guide, lines)


def indexes(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    manifest = (root / "parts_source/catalogue.txt").read_text(encoding="utf-8").splitlines()
    families = defaultdict(list)
    holders = defaultdict(list)
    published = 0
    rendered_tools = []
    cordless = []
    for identifier in manifest:
        folder = root / "parts" / identifier
        if not (folder / "README.md").exists():
            continue
        part = read_yaml(folder / "working.yaml")
        published += 1
        if part.get("battery_platforms") or part.get("reported_battery_platforms"):
            cordless.append(part)
        if (folder / "three_d_model/render.png").is_file():
            rendered_tools.append(part)
        families[taxonomy_branch(part)].append(part)
        for holder in part["holders"]:
            holders[holder["id"]].append((part, holder["quantity"]))
    nav = root / "navigation_oomp"
    children = defaultdict(set)
    totals = defaultdict(int)
    for branch, tools in families.items():
        if branch[:3] == ("tool", "battery", "pack"):
            tools.sort(key=pack_capacity)
        for depth, label in enumerate(branch):
            children[branch[:depth]].add(label)
            totals[branch[:depth + 1]] += len(tools)
    for branch in sorted(children.keys() | families.keys()):
        heading = " / ".join(level.replace("_", " ").title() for level in branch)
        lines = [f"# {heading or 'Tool taxonomy'}", ""]
        if branch:
            lines.extend(["[Up one level](../)", ""])
        for label in sorted(children.get(branch, ())):
            count = totals[branch + (label,)]
            lines.append(f"- [{label.replace('_', ' ').title()}]({label}/) ({count})")
        if branch in families:
            prefix = "../" * (len(branch) + 1)
            lines.extend(["", "| Tool | Geometry |", "| --- | --- |"])
            for part in families[branch]:
                lines.append(f'| [{part["title"]}]({prefix}parts/{part["oomp_id"]}/) | {model_label(part)} |')
        update_page(nav.joinpath(*branch, "README.md"), lines)
    # Preserve links to the previous flat family pages after splitting their levels.
    for old, target in FAMILY_ALIASES.items():
        if target in totals:
            label = " / ".join(target[1:]).replace("_", " ").title()
            update_page(nav / target[0] / old / "README.md",
                        [f"# {label}", "", f"[Browse {label}](../{'/'.join(target[1:])}/)"])
    lines = [
        "# Tools by holder", "",
        f"{len(holders)} layouts from the OOBB part holder v5 catalogue. Each entry gives the number of places for each tool. The source checkout stores the original README and print files under `parts/<holder ID>/`.", "",
        f"[Holder inventory]({HOLDER_PROJECT}/blob/main/TOOLS.md) · [Local source snapshot](source_file/tool_references/holder_v5.yaml)", "",
        "| Holder and source preview | Tools and quantities |", "| --- | --- |",
    ]
    for identifier in sorted(holders):
        label = identifier.removeprefix("oobb_part_holder_tool_").replace("_", " ")
        links = [f'[{part["title"]}](parts/{part["oomp_id"]}/README.md) × {quantity}'
                 for part, quantity in holders[identifier]]
        if (root / "source_file/tool_references/holders" / (identifier + ".pdf")).is_file():
            entry = f'[{label}]({holder_readme(identifier)}) · [Print booklet (PDF)](source_file/tool_references/holders/{identifier}.pdf)'
        else:
            entry = f'[{label}](source_file/tool_references/holders/{identifier}.jpg) · [holder files]({HOLDER_PROJECT}/blob/main/parts/{identifier}/README.md)'
        lines.append(f'| <a id="{identifier}"></a>{entry} | {"<br>".join(links)} |')
    update_page(root / "HOLDERS.md", lines)
    lines = ["# OOMP tool catalogue", ""]
    if all((root / "output/focus" / name).is_file() for name in ("focus.png", "focus.blend")):
        lines.extend([
            "[![DeWalt drill, two impact drivers and three battery packs beside two A4 drawings](output/focus/focus.png)](output/focus/focus.png)",
            "",
            "[Open the Blender scene](output/focus/focus.blend) · [Print the two drawings](BLENDER.md#workbench-scene) · [Scene layout](config/focus.yaml)",
            "",
        ])
        featured = []
        for item in read_yaml(root / "config/focus.yaml")["items"]:
            directory = root / "parts" / item["part"]
            if (directory / "README.md").is_file():
                model = read_yaml(directory / "working.yaml")["model_label"]
                featured.append(f'[{model}](parts/{directory.name}/README.md)')
        if featured:
            lines.extend(["**On the workbench**  " + " · ".join(featured), ""])
    lines.extend([
        f"Browse {published} workshop tools, batteries, chargers and stationery items by [taxonomy](navigation_oomp/README.md) or [holder layout](HOLDERS.md). Each part page links to its available drawings, models and sources.",
        "",
        "[Build guide](BUILD.md) · [Drill and driver guide](DRILL_DRIVER_GUIDE.md) · [Battery guide](BATTERY_GUIDE.md) · [Blender guide](BLENDER.md) · [Tool definitions](config/part_details/) · [Helper gallery](helper/documentation.md) · [Source files](source_file/tool_references/)",
    ])
    if (root / "output/pdf/tool_contact_sheets.pdf").is_file():
        lines.extend(["", "[Drawing and render contact sheets (PDF)](output/pdf/tool_contact_sheets.pdf) · [Overview images](output/pdf/)"])
    sample = "parts/tool_stapler_draper_8692"
    drawings = [("A4 sheet", "working_a4.svg"), ("1:1 outline", "outline.svg"), ("Drawer label", "label_drawer.svg")]
    examples = [f"[{label}]({sample}/{name})" for label, name in drawings if (root / sample / name).is_file()]
    if examples:
        lines.extend(["", "Example outputs for the Draper stapler · " + " · ".join(examples)])
    if (root / "output/pdf/ryobi_one_plus.pdf").is_file():
        lines.extend(["", "## Ryobi ONE+", "",
                      "[![Ryobi ONE+ tools and batteries](output/pdf/ryobi_one_plus.png)](output/pdf/ryobi_one_plus.pdf)"])
    if (root / "output/pdf/battery_all.pdf").is_file():
        lines.extend(["", "## DeWalt batteries at a common scale", "",
                      "[![Standard XR, POWERSTACK and FLEXVOLT side profiles](output/pdf/battery_all.png)](output/pdf/battery_all.pdf)", "",
                      "[All twelve DeWalt packs](output/pdf/battery_all.pdf) · "
                      "[Standard XR](output/pdf/battery_standard_xr.pdf) · "
                      "[POWERSTACK](output/pdf/battery_powerstack.pdf) · "
                      "[FLEXVOLT](output/pdf/battery_flexvolt.pdf)"])
    if cordless:
        cordless_index(root=root, tools=cordless)
        lines.extend(["", "[Cordless tools, battery sizes and charger](parts/CORDLESS_TOOL_TAXONOMY.md)"])
    if rendered_tools:
        lines.extend(["", "## Blender renders", ""])
        for part in rendered_tools:
            sheet = f'parts/{part["oomp_id"]}/review.png'
            if part.get("review_sheet") and (root / sheet).is_file():
                links = [f'[{part["print_title"]} review sheet]({sheet})']
                comparison = f'parts/{part["oomp_id"]}/comparison.png'
                if part.get("photo_comparison") and (root / comparison).is_file():
                    caption = "Photo comparison" if part["photo_comparison"].get("reference_label") else "Workshop comparison"
                    links.append(f'[{caption}]({comparison})')
                lines.extend([" · ".join(links), ""])
        # Two tools per row keeps each preview large enough to inspect on GitHub.
        for start in range(0, len(rendered_tools), 2):
            headings = []
            previews = []
            for part in rendered_tools[start:start + 2]:
                directory = f'parts/{part["oomp_id"]}'
                title = part["title"]
                page = f"{directory}/README.md"
                headings.append(f"[{title}]({page})")
                previews.append(f"[![{title}]({directory}/three_d_model/render.png)]({page})")
            lines.extend(["| " + " | ".join(headings) + " |", "| " + " | ".join("---" for _ in headings) + " |",
                          "| " + " | ".join(previews) + " |", ""])
        if (root / "parts/PHOTO_MODELS.md").is_file():
            lines.append("[Photographs, dimensions and modelling notes](parts/PHOTO_MODELS.md)")
    guides = [(part, holder["id"]) for part in rendered_tools for holder in part["holders"]
              if (root / "source_file/tool_references/holders" / (holder["id"]+".pdf")).is_file()]
    if guides:
        lines.extend(["", "## Tools in their holders", "", "The illustrated booklets show the printed holders and how the tools fit into their openings.", ""])
        for part, identifier in guides:
            lines.append(f'- [{part["title"]} holder README]({holder_readme(identifier)}) · [Print booklet (PDF)](source_file/tool_references/holders/{identifier}.pdf)')
    lines.extend(["", "## Catalogue", "",
             f"{published} tool records cover {len(holders)} holder layouts. Browse by [OOMP taxonomy](navigation_oomp/README.md) or [holder layout](HOLDERS.md).",
             "", "| Tool | Geometry |", "| --- | --- |"])
    for group in sorted(families):
        for part in families[group]:
            lines.append(f'| [{part["title"]}](parts/{part["oomp_id"]}/README.md) | {model_label(part)} |')
    update_page(root / "README.md", lines)


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    for folder, part in records(**kwargs):
        if part["model_kind"] == "photo_reference":
            for asset in (ROOT / "source_file/catalogue").glob("*"):
                if asset.is_file() and asset.name != "CORDLESS_TOOL_TAXONOMY.md":
                    write_file(root / "parts" / asset.name, asset.read_bytes())
        if part.get("review_sheet"):
            import working_review
            working_review.publish(folder=folder, part=part)
        part_page(folder=folder, part=part)
    if kwargs.get("run_contact_sheets", False):
        import working_contact_sheets
        working_contact_sheets.main(root=root)
        import working_battery_contact_sheets
        working_battery_contact_sheets.main(root=root)
        import working_review
        working_review.platform_sheet(root=root, platform="18_volt_ryobi_one_plus",
                                      title="Ryobi ONE+   /   18 V", filename="ryobi_one_plus")
    indexes(**kwargs)


if __name__ == "__main__":
    main(**cli_options())
