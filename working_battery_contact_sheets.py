"""Common-scale DeWalt battery family sheets from the published side renders."""

from io import BytesIO
from math import ceil
from pathlib import Path

import pymupdf
from PIL import Image
from reportlab.lib.utils import ImageReader

from tool_catalogue import ROOT, records, write_file
from tool_presentation import layout as style, manual, page_image


FAMILIES = (
    ("standard_xr", "Standard XR batteries", ("DCB181", "DCB182", "DCB183", "DCB184", "DCB185", "DCB187")),
    ("powerstack", "POWERSTACK batteries", ("DCBP034", "DCBP318", "DCBP518")),
    ("flexvolt", "FLEXVOLT batteries", ("DCB546", "DCB547", "DCB548")),
)
POINTS_PER_MM = 1.15


def scaled_width(**kwargs):
    length = kwargs["length_mm"]
    points_per_mm = kwargs.get("points_per_mm", POINTS_PER_MM)
    if length <= 0 or points_per_mm <= 0:
        raise ValueError("Length and scale must be positive")
    return length * points_per_mm


def collect(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    wanted = {code for _, _, codes in FAMILIES for code in codes}
    found = {}
    for folder, part in records(root=root):
        code = part.get("model_label")
        image = folder / "three_d_model/render_side.png"
        if code not in wanted or part.get("model_kind") != "battery_pack" or not image.is_file():
            continue
        if code in found:
            raise ValueError(f"Duplicate battery model label {code}")
        found[code] = {
            "folder": folder,
            "part": part,
            "image": image,
        }
    return found


def drawing_image(**kwargs):
    image = Image.open(kwargs["path"]).convert("RGBA")
    alpha = image.getchannel("A")
    bounds = alpha.getbbox()
    if not bounds:
        raise ValueError(f"Empty side render {kwargs['path']}")
    cropped = image.crop(bounds)
    data = BytesIO()
    cropped.save(data, format="PNG")
    data.seek(0)
    return ImageReader(data), cropped.width, cropped.height


def publish(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    slug = kwargs["slug"]
    title = kwargs["title"]
    items = kwargs["items"]
    columns = kwargs.get("columns", 3)
    scale = kwargs.get("points_per_mm", POINTS_PER_MM)
    rows = ceil(len(items) / columns)
    if rows > 3:
        raise ValueError("At most three rows fit on a contact sheet")
    data = BytesIO()
    book = manual(title=title, buffer=data)
    book.page(title, "Orthographic CAD side views at a common physical scale; dimensions are nominal or estimated.")
    left = 42
    right = book.width - 42
    gap = 12
    cell_width = (right - left - gap * (columns - 1)) / columns
    large_family = kwargs.get("large_family", False)
    image_height = 180 if large_family else 119
    row_height = 220 if large_family else 152
    start_y = 180 if large_family and rows == 1 else 110
    for index, item in enumerate(items):
        row, col = divmod(index, columns)
        x = left + col * (cell_width + gap)
        y = start_y + row * row_height
        part = item["part"]
        length = float(part["parameters"]["length_mm"])
        width = scaled_width(length_mm=length, points_per_mm=scale)
        source, iw, ih = drawing_image(path=item["image"])
        height = width * ih / iw
        if width > cell_width - 4 or height > image_height:
            raise ValueError(f"{part['model_label']} does not fit at the common scale")
        x_image = x + (cell_width - width) / 2
        top = y + image_height - height
        book.canvas.drawImage(source, x_image, book.height - top - height,
                              width, height, mask="auto")
        book.text(x + 2, y + image_height + 6, part["model_label"], 10, True, style.INK)
        parameters = part["parameters"]
        dims = f"{parameters['length_mm']:g} × {parameters['width_mm']:g} × {parameters['height_mm']:g} mm"
        book.text(x + 2, y + image_height + 20, dims, 8, False, style.GREY)
    bar_y = 593
    book.line(left, bar_y, left + 50 * scale, bar_y, style.ACCENT, 1.4)
    book.line(left, bar_y - 4, left, bar_y + 4, style.ACCENT, 1)
    book.line(left + 50 * scale, bar_y - 4, left + 50 * scale, bar_y + 4, style.ACCENT, 1)
    book.text(left + 50 * scale + 9, bar_y - 5, "50 mm at image scale", 9, False, style.ACCENT)
    book.text(left, 615, "Compare proportions only; confirm actual dimensions and slide fit on a physical pack.", 8, False, style.GREY)
    book.finish()
    book.save()
    pdf_data = data.getvalue()
    output = root / "output/pdf" / f"battery_{slug}.pdf"
    write_file(output, pdf_data)
    with pymupdf.open(stream=pdf_data, filetype="pdf") as document:
        write_file(output.with_suffix(".png"), page_image(pdf=document, index=0, width=2400))
    return output


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    found = collect(root=root)
    paths = []
    all_items = []
    for slug, title, codes in FAMILIES:
        if not all(code in found for code in codes):
            continue
        items = []
        for code in codes:
            items.append(found[code])
            all_items.append(found[code])
        paths.append(publish(root=root, slug=slug, title=title, items=items, columns=3,
                             points_per_mm=1.65, large_family=True))
    if len(all_items) == 12:
        paths.append(publish(root=root, slug="all", title="DeWalt battery comparison", items=all_items, columns=4))
    return paths


if __name__ == "__main__":
    for path in main():
        print(path)
