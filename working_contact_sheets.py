"""Contact sheets from the published tool drawings and existing Blender images."""
from io import BytesIO
from math import ceil
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

import resvg_py
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen.canvas import Canvas

from tool_catalogue import ROOT, read_yaml, write_file


INK = "#123B3D"
TEAL = "#007465"
OCHRE = "#975006"
PAPER = "#F2F5F2"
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
        ("renders", "Studio renders", "rendered", STUDIO, 3, 6),
        ("top_views", "Top views", "rendered", TOP, 3, 6),
        ("drawings", "Drawings of rendered tools", "rendered", DRAWING, 3, 6),
        ("next", "Drawings awaiting renders", "drawings", DRAWING, 3, 5),
        ("clearances", "Holder clearances", "clearance", DRAWING, 2, 4),
    )
    for key, name, group, asset, columns, rows in views:
        items = groups[group]
        capacity = rows * columns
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


def label(pdf, x, y, text, size=11, colour=INK, font="Helvetica", width=None):
    if width:
        size = min(size, size * width / max(1, pdf.stringWidth(text, font, size)))
    pdf.setFillColor(HexColor(colour))
    pdf.setFont(font, size)
    pdf.drawString(x, y, text)


def picture(pdf, path, x, y, width, height, pixels=1050):
    if path.suffix == ".svg":
        # Explicit DPI keeps millimetre-based SVGs at the same aspect as their viewBox.
        png = resvg_py.svg_to_bytes(
            svg_string=path.read_text(encoding="utf-8"),
            width=pixels,
            dpi=96,
            background="#ffffff",
        )
        source = ImageReader(BytesIO(png))
    else:
        source = str(path)
    pdf.drawImage(source, x, y, width, height, preserveAspectRatio=True, anchor="c", mask="auto")


def block(pdf, x, y, width, height, colour="#FFFFFF"):
    pdf.setFillColor(HexColor(colour))
    pdf.rect(x, y, width, height, fill=1, stroke=0)


def heading(pdf, size, key, title, strap, subtitle, colour):
    width, height = size
    pdf.setPageSize(size)
    pdf.bookmarkPage(key)
    pdf.addOutlineEntry(title, key)
    block(pdf, 0, 0, width, height, PAPER)
    block(pdf, 32, height - 39, 21, 8, colour)
    label(pdf, 63, height - 39, "OOMP    /    TOOL CATALOGUE     +     " + strap, 10, colour, "Helvetica-Bold")
    label(pdf, 31, height - 77, title, 29, INK, "Helvetica-Bold", width - 66)
    label(pdf, 32, height - 98, subtitle, 12, INK, width=width - 66)
    label(pdf, 32, 23, "Reduced previews   /   Check the original drawings and measure the physical tool before designing for fit.", 10)
    label(pdf, width - 64, 22, f"{pdf.getPageNumber():02}", 14, colour, "Helvetica-Bold")


def overview(pdf, sheet):
    width, height = A3
    items = sheet["items"]
    columns = sheet["columns"]
    pocket = sheet["group"] == "clearance"
    accent = OCHRE if pocket else TEAL
    subtitle = "Select a tool to see the drawing, available views and dimensional evidence."
    if pocket:
        subtitle = "These dimensions belong to the holder pockets. Measure the tools before modelling their outer surfaces."
    heading(pdf, A3, sheet["slug"], sheet["name"], f'{len(items):02} PARTS', subtitle, accent)
    gap = 10
    w = (width - 64 + gap) / columns - gap
    h = (height - 166 + gap) / sheet["rows"] - gap
    for i, item in enumerate(items):
        row, col = divmod(i, columns)
        x = 32 + col * (w + gap)
        y = height - 119 - h - row * (h + gap)
        block(pdf, x, y, w, h)
        picture(pdf, item["folder"] / sheet["asset"], x + 3, y + 32, w - 6, h - 36)
        kind = item["part"]["model_kind"]
        tag = "Box" if kind == "box" else "Photo" if kind == "photo_reference" else ""
        title = f'{item["title"]}   /   {tag}' if tag else item["title"]
        label(pdf, x + 10, y + 11, title, 11.5, INK, "Helvetica-Bold", w - 53)
        label(pdf, x + w - 31, y + 11, f'{item["page"]:02}', 11, accent, "Helvetica-Bold")
        pdf.linkRect("", item["folder"].name, (x, y, x + w, y + h), thickness=0)
    if sheet["group"] == "drawings" and len(items) % columns == 1:
        missing = sum(
            any("material" not in segment for segment in item["part"]["oobb_details"]["segments"])
            for item in items
        )
        x = 32 + w + gap + 16
        label(pdf, x, 47 + h * 0.67, "BEFORE RENDERING", 11, accent, "Helvetica-Bold")
        note = (f"{missing} of these {len(items)} models need materials. "
                "Check each segment and the colours of the actual tool. "
                "Use the evidence on each part page to distinguish measured sizes from representative dimensions.")
        for i, line in enumerate(simpleSplit(note, "Helvetica", 14, width - x - 58)):
            label(pdf, x, 47 + h * 0.67 - 25 - i * 19, line, 14)
    pdf.showPage()


def panel(pdf, folder, asset, caption, x, y, width, height):
    label(pdf, x, y + height + 9, caption, 10.5, TEAL, "Helvetica-Bold")
    block(pdf, x, y, width, height)
    pixels = 2050 if asset == A4_VIEW else 1150
    picture(pdf, folder / asset, x, y, width, height, pixels)


def detail(pdf, item):
    width, height = landscape(A3)
    folder = item["folder"]
    part = item["part"]
    pocket = item["group"] == "clearance"
    kind = part["model_kind"]
    description = {
        "box": "BOUNDING BOX ONLY",
        "photo_reference": "PHOTO ESTIMATE",
        "holder_envelope": "HOLDER CLEARANCE ONLY",
    }.get(kind, "EXTERNAL REFERENCE")
    accent = OCHRE if pocket or kind == "box" else TEAL
    strap = f'{description}     /     {part["md5_6"].upper()}'
    heading(pdf, (width, height), folder.name, item["title"], strap, folder.name, accent)
    label(pdf, width - 173, height - 39, "<   BACK TO DRAWINGS", 11, accent, "Helvetica-Bold")
    pdf.linkRect("", item["back"], (width - 180, height - 48, width - 28, height - 21), thickness=0)

    primary = A4_VIEW if (folder / A4_VIEW).is_file() else DRAWING
    caption = "01    /    HOLDER POCKET" if pocket else "01    /    TOOL DRAWING"
    panel(pdf, folder, primary, caption, 32, 168, 742, 525)
    views = []
    if not pocket:
        for asset, name in ((STUDIO, "STUDIO RENDER"), (TOP, "TOP RENDER")):
            if (folder / asset).is_file():
                views.append((asset, name))
    if primary != DRAWING:
        views.append((DRAWING, "ORTHOGRAPHIC VIEWS"))
    if not pocket and (folder / HOLDER).is_file():
        views.append((HOLDER, "HOLDER CLEARANCE"))
    for i, (asset, name) in enumerate(views[:2]):
        panel(pdf, folder, asset, f"0{i + 2}    /    {name}", 795, 448 - i * 280, width - 827, 245)
    if len(views) < 2:
        label(pdf, 795, 387, "MEASUREMENTS NEEDED" if pocket else "RENDER STATUS", 11, accent, "Helvetica-Bold")
        message = ("Measure the tool's length, maximum width and thickness. Record any steps or changes in section separately."
                   if pocket else "A complete pair of studio and top renders is unavailable for this drawing.")
        for i, line in enumerate(simpleSplit(message, "Helvetica", 14, width - 840)):
            label(pdf, 795, 361 - 19 * i, line, 14)
    block(pdf, 32, 58, width - 64, 92)
    block(pdf, 32, 58, 4, 92, accent)
    label(pdf, 50, 127, "DIMENSIONAL EVIDENCE", 10.5, accent, "Helvetica-Bold")
    note = part.get("model_note") or "Check the part definition for dimensions and estimates."
    lines = simpleSplit(note, "Helvetica", 13, width - 110)
    for i, line in enumerate(lines):
        label(pdf, 50, 105 - 17 * i, line, 13)
    pdf.showPage()


def previews(**kwargs):
    path = kwargs["path"]
    sheets = kwargs["sheets"]
    converter = shutil.which("pdftoppm")
    if not converter:
        print("Install Poppler for PNG overview sheets. The PDF is complete.")
        return
    with TemporaryDirectory() as temp:
        prefix = Path(temp) / "sheet"
        subprocess.run([
            converter, "-png", "-l", str(len(sheets)), "-scale-to", "2850",
            str(path), str(prefix),
        ], check=True)
        for image in Path(temp).glob("sheet-*.png"):
            page = int(image.stem.split("-")[-1])
            filename = sheets[page - 1]["slug"] + ".png"
            write_file(path.with_name(filename), image.read_bytes())


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    make_previews = kwargs.get("make_previews", True)
    path = root / "output/pdf/tool_contact_sheets.pdf"
    sheets, parts = layout(groups=collect(root=root))
    if not parts:
        return
    buffer = BytesIO()
    pdf = Canvas(buffer, pagesize=A3, invariant=1, pageCompression=1)
    pdf.setTitle("OOMP tools | Drawings and renders")
    pdf.setAuthor("OOMP")
    for sheet in sheets:
        overview(pdf, sheet)
    for item in parts:
        detail(pdf, item)
    pdf.save()
    write_file(path, buffer.getvalue())
    if make_previews:
        previews(path=path, sheets=sheets)
    print(f"{path} / {len(sheets)} overviews and {len(parts)} part sheets")
    return path


if __name__ == "__main__":
    main()
