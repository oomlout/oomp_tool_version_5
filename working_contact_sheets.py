"""Contact sheets from the published tool drawings and existing Blender images."""
from io import BytesIO
from math import ceil
from pathlib import Path
import re
from xml.sax.saxutils import escape

import pymupdf

from tool_catalogue import ROOT, read_yaml, write_file
from tool_presentation import caption, layout as style, manual, page_image, picture


STUDIO = "three_d_model/render.png"
TOP = "three_d_model/render_top.png"
DRAWING = "working.svg"
A4_VIEW = "working_a4.svg"
HOLDER = "holder_profile.svg"


def collect(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    groups = {
        "rendered": [],
        "drawings": [],
        "clearance": [],
    }
    manifest = root / "parts_source/catalogue.txt"
    for identifier in manifest.read_text(encoding="utf-8").splitlines():
        folder = root / "parts" / identifier
        if not (folder / "working.yaml").is_file():
            continue
        part = read_yaml(folder / "working.yaml")
        kind = part["model_kind"]
        if kind == "catalogue" or not (folder / DRAWING).is_file():
            continue
        if kind == "holder_envelope":
            group = "clearance"
        elif (folder / STUDIO).is_file() and (folder / TOP).is_file():
            group = "rendered"
        else:
            group = "drawings"
        item = {
            "folder": folder,
            "part": part,
            "title": part.get("print_title") or part["title"],
            "group": group,
        }
        groups[group].append(item)

    for items in groups.values():
        items.sort(key=sort_key)
    return groups


def sort_key(item):
    kind = item["part"]["model_kind"]
    family = "spanner" if kind.endswith("_spanner") else kind
    tokens = re.split(r"(\d+(?:\.\d+)?)", item["title"].casefold())
    return family, [float(word) if i % 2 else word for i, word in enumerate(tokens)]


def layout(**kwargs):
    groups = kwargs["groups"]
    sheets = []
    views = (
        ("renders", "Studio renders", "rendered", STUDIO, 4, 3),
        ("top_views", "Top views", "rendered", TOP, 4, 3),
        ("drawings", "Drawings of rendered tools", "rendered", DRAWING, 4, 3),
        ("next", "Drawings awaiting renders", "drawings", DRAWING, 4, 3),
        ("clearances", "Holder clearances", "clearance", DRAWING, 4, 2),
    )
    for key, name, group, asset, columns, rows in views:
        items = groups[group]
        capacity = rows * columns
        if len(items) > capacity:
            # Share whole rows across pages to avoid a final grid with just one tool.
            pages = ceil(len(items) / capacity)
            capacity = ceil(len(items) / (columns * pages)) * columns
        for start in range(0, len(items), capacity):
            subset = items[start:start + capacity]
            slug = key if start == 0 else f"{key}_{start // capacity + 1}"
            sheets.append({
                "slug": slug,
                "name": name,
                "group": group,
                "asset": asset,
                "items": subset,
                "columns": columns,
                "rows": max(1, ceil(len(subset) / columns)),
            })
            if asset == DRAWING:
                for item in subset:
                    item["back"] = slug
    parts = [item for items in groups.values() for item in items]
    for number, item in enumerate(parts, len(sheets) + 1):
        item["page"] = number
    return sheets, parts


def heading(book, key, title, subtitle):
    book.canvas.bookmarkPage(key)
    book.canvas.addOutlineEntry(title, key)
    book.page(title, escape(subtitle))


def overview(book, sheet):
    items = sheet["items"]
    columns = sheet["columns"]
    subtitle = "Select a tool for its drawing, available views and measurements."
    if sheet["group"] == "clearance":
        subtitle = "These dimensions describe the holder pockets. Measure the tools before modelling their outer surfaces."
    heading(book, sheet["slug"], sheet["name"], subtitle)
    gap = 14
    w = (book.width - 84 + gap) / columns - gap
    h = (book.height - 146) / sheet["rows"]
    for i, item in enumerate(items):
        row, col = divmod(i, columns)
        x = 42 + col * (w + gap)
        y = 104 + row * h
        picture(book, item["folder"] / sheet["asset"], x, y, w, h-36)
        kind = item["part"]["model_kind"]
        tag = " (box)" if kind == "box" else " (photo estimate)" if kind == "photo_reference" else ""
        caption(book, x, y+h-34, item["title"] + tag, w, f' p. {item["page"]}')
        book.canvas.linkRect("", item["folder"].name, (x, book.height-y-h, x+w, book.height-y), thickness=0)
    book.finish()


def detail(book, item):
    folder = item["folder"]
    part = item["part"]
    pocket = item["group"] == "clearance"
    description = {
        "box": "Bounding box only",
        "photo_reference": "Estimated from a photograph",
        "holder_envelope": "Holder clearance only",
    }.get(part["model_kind"], "External tool reference")
    subtitle = f'{description}. Use the original SVG for scale printing. Part {part["md5_6"].upper()}.'
    heading(book, folder.name, item["title"], subtitle)
    book.text(book.width-141, 77, "Back to drawings", 10.5, True, style.ACCENT)
    book.canvas.linkRect("", item["back"], (book.width-145, book.height-95, book.width-42, book.height-72), thickness=0)

    primary = A4_VIEW if (folder / A4_VIEW).is_file() else DRAWING
    picture(book, folder / primary, 42, 108, 566, 400, pixels=2050)
    caption(book, 42, 513, "Holder pocket" if pocket else "Tool drawing", 566)
    views = []
    if not pocket:
        for asset, name in ((STUDIO, "CAD render"), (TOP, "Top view")):
            if (folder / asset).is_file():
                views.append((asset, name))
    if primary != DRAWING:
        views.append((DRAWING, "Orthographic views"))
    if not pocket and (folder / HOLDER).is_file():
        views.append((HOLDER, "Holder clearance"))
    for i, (asset, name) in enumerate(views[:2]):
        y = 108 + i * 214
        picture(book, folder / asset, 628, y, 230, 186)
        caption(book, 628, y+191, name, 230)
    if len(views) < 2:
        message = ("Measure the tool’s length, width and thickness. Record any changes in section separately."
                   if pocket else "Studio and top views are pending.")
        book.paragraph(628, 360, message, 230)
    book.line(42, 548, book.width-42, 548)
    note = part.get("model_note") or "Check the part definition for dimensions and estimates."
    book.paragraph(42, 563, escape(note), book.width-84)
    book.finish()


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    make_previews = kwargs.get("make_previews", True)
    path = root / "output/pdf/tool_contact_sheets.pdf"
    sheets, parts = layout(groups=collect(root=root))
    if not parts:
        return
    buffer = BytesIO()
    book = manual(title="Tool drawings and renders", buffer=buffer)
    for sheet in sheets:
        overview(book, sheet)
    for item in parts:
        detail(book, item)
    book.save()
    write_file(path, buffer.getvalue())
    if make_previews:
        with pymupdf.open(stream=buffer.getvalue(), filetype="pdf") as pdf:
            for index, sheet in enumerate(sheets):
                filename = path.with_name(sheet["slug"] + ".png")
                write_file(filename, page_image(pdf=pdf, index=index, width=2850))
    print(f"{path} / {len(sheets)} overviews and {len(parts)} part sheets")
    return path


if __name__ == "__main__":
    main()
