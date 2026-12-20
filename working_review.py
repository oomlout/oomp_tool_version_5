"""Publish tool and pack reviews with the OOBB technical presentation layout."""
from io import BytesIO
from xml.sax.saxutils import escape

import pymupdf
from PIL import Image

from tool_catalogue import cli_options, records, write_file
from tool_presentation import caption, layout, manual, page_image, picture


def review(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    config = part["review_sheet"]
    width = kwargs.get("width", 1800)
    title = part["print_title"]
    buffer = BytesIO()
    book = manual(title=title, buffer=buffer)
    book.page(title, escape(config["subtitle"]))
    slots = (
        (42, 104, 376, 322),
        (439, 104, 196, 151),
        (662, 104, 196, 151),
        (439, 276, 196, 150),
        (662, 276, 196, 150),
    )
    for (name, label), (x, y, w, h) in zip(config["views"].items(), slots, strict=True):
        if name not in part["blender"]["views"]:
            raise ValueError(f"Missing configured review view {name}")
        path = folder / "three_d_model" / (name + ".png")
        picture(book, path, x, y, w, h)
        caption(book, x, y+h+2, label, w)

    book.line(42, 452, book.width-42, 452)
    picture(book, folder / "working.svg", 42, 460, 350, 174, pixels=1440)
    for index, (label, field) in enumerate(config["checks"].items()):
        x = 420 + 148 * index
        caption(book, x, 470, label, 140)
        book.text(x, 490, f'{part["parameters"][field]:g} mm', 19, True, layout.ACCENT)
    y = 530
    for note in config["notes"]:
        y = book.paragraph(420, y, escape(note), book.width-462, size=10.5) + 4
    if y > book.height-36:
        raise ValueError("Shorten the review notes to leave room for the OOBB footer")
    book.finish()
    book.save()
    with pymupdf.open(stream=buffer.getvalue(), filetype="pdf") as pdf:
        return page_image(pdf=pdf, width=width)


def aligned_view(book, path, x, y, width, height, **kwargs):
    """Frame the original on the PDF page without changing the source file."""
    window = kwargs.get("window")
    with Image.open(path) as source:
        w, h = source.size
        if window is None:
            window = source.getchannel("A").getbbox() if "A" in source.getbands() else source.getbbox()
    left, top, right, bottom = window or (0, 0, w, h)
    scale = min(width / (right-left), height / (bottom-top))
    cx = x + width / 2 - scale*(left+right)/2
    cy = y + height / 2 - scale*(top+bottom)/2
    canvas = book.canvas
    canvas.saveState()
    clip = canvas.beginPath()
    clip.rect(x, book.height-y-height, width, height)
    canvas.clipPath(clip, stroke=0)
    picture(book, path, cx, cy, w*scale, h*scale)
    canvas.restoreState()


def landscape_pairs(book, **kwargs):
    """Put each wide reference directly above its matched CAD view."""
    part = kwargs["part"]
    folder = kwargs["folder"]
    order = part["photo_comparison"]["order"]
    gap = kwargs.get("gap",14)
    if not 3 <= len(order) <= 5:
        raise ValueError("Use three to five wide comparison views")
    width = (book.width-84-gap*(len(order)-1))/len(order)
    for i,key in enumerate(order):
        item = part["workshop_views"][key]
        x = 42+i*(width+gap)
        book.text(x,110,key.replace("_"," ").capitalize(),13,True)
        aligned_view(book,folder/item["file"],x,133,width,120,window=item["window"])
        model = folder/"three_d_model"/(item["view"]+".png")
        aligned_view(book,model,x+5,271,width-10,108)
        end = book.paragraph(x,398,escape(item["observation"]),width,size=10.5)
        if end > 464:
            raise ValueError(f"Shorten the {key} comparison caption")


def comparison(**kwargs):
    part = kwargs["part"]
    folder = kwargs["folder"]
    config = part["photo_comparison"]
    widths = config.get("column_widths_pt", [260, 260, 260])
    buffer = BytesIO()
    title = part["print_title"] + " workshop comparison"
    book = manual(title=title, buffer=buffer)
    if config.get("layout") == "landscape":
        label = config.get("reference_label","Workshop photographs")
        book.page(part["print_title"]+" comparison",escape(label)+" above, matching CAD views below. Each view is framed independently.")
        landscape_pairs(book,part=part,folder=folder)
    else:
        book.page(title, "Workshop photographs on the left and updated CAD renders on the right. Perspective differs between views.")
        portrait_pairs(book,config=config,part=part,folder=folder,widths=widths)
    book.line(42,467,book.width-42,467)
    y = 488
    for name in config["sections"]:
        book.text(42,y,name,11,True)
        y = book.paragraph(178,y,escape(config["sections"][name]),book.width-220) + 14
    if y > book.height-30:
        raise ValueError("Comparison notes exceed the page")
    book.finish()
    book.save()
    with pymupdf.open(stream=buffer.getvalue(),filetype="pdf") as pdf:
        return page_image(pdf=pdf,width=2160)


def portrait_pairs(book, **kwargs):
    widths = kwargs["widths"]
    config = kwargs["config"]
    part = kwargs["part"]
    folder = kwargs["folder"]
    if len(widths) != 3 or min(widths) < 180 or sum(widths) > book.width - 118:
        raise ValueError("Fit three photo pairs inside the OOBB page margins")
    x = 42
    for direction, column in zip(config["order"], widths, strict=True):
        item = part["workshop_views"][direction]
        half = (column-6) / 2
        book.text(x, 110, direction.capitalize(), 13, True)
        aligned_view(book, folder / item["file"], x, 135, half, 253, window=item["window"])
        model = folder / "three_d_model" / (item["view"] + ".png")
        aligned_view(book, model, x+half+6, 152, half, 219)
        end = book.paragraph(x, 400, escape(item["observation"]), column-6, size=10.5)
        if end > 464:
            raise ValueError(f"Shorten the {direction} comparison caption")
        x += column + 17


def publish(**kwargs):
    folder = kwargs["folder"]
    part = kwargs["part"]
    config = part.get("review_sheet")
    if not config:
        return
    required = [folder / "three_d_model" / (name + ".png") for name in config["views"]]
    required.append(folder / "working.svg")
    if all(path.is_file() for path in required):
        write_file(folder / "review.png", review(**kwargs))
        if part.get("photo_comparison"):
            write_file(folder / "comparison.png", comparison(**kwargs))


def main(**kwargs):
    for folder, part in records(**kwargs):
        publish(folder=folder, part=part)


if __name__ == "__main__":
    main(**cli_options())
