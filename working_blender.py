"""Adapt the active OOMP manifest to the shared Blender helpers."""
from pathlib import Path

from helper.blender.pipeline import publish
from tool_catalogue import ROOT, cli_options, read_yaml, records


def renderable(**kwargs):
    part = kwargs["part"]
    if not part.get("run_blender", True) or part["model_kind"] in ("catalogue", "holder_envelope"):
        return False
    if "blender" in part:
        return True
    details = part["oobb_details"]
    segments = details["segments"]
    return bool(details["run_scad"] and segments and all("material" in s for s in segments))


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    selected = []
    for folder, part in records(**kwargs):
        if renderable(part=part):
            # Older coloured models predate the per-part Blender mapping.
            part.setdefault("blender", {})
            selected.append((folder, part))
    publish(selected, **kwargs)
    if any(part["model_kind"] == "photo_reference" for _, part in selected):
        overview(parts_folder=root / "parts")


def overview(**kwargs):
    """Legacy photo comparison, published only when all four sources exist."""
    from io import BytesIO
    from PIL import Image, ImageDraw, ImageFont
    from tool_catalogue import write_file

    parts_folder = kwargs["parts_folder"]
    titles = read_yaml(ROOT / "config/photo_render_overview.yaml")
    images = [parts_folder / part / "three_d_model/render.png" for part in titles]
    if not all(path.is_file() for path in images):
        return
    sheet = Image.new("RGB", (1200, 834), "#f2f1ef")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=20)
    for index, (title, path) in enumerate(zip(titles.values(), images)):
        x, y = index % 2 * 600, index // 2 * 417
        with Image.open(path) as source:
            panel = source.convert("RGB")
        panel.thumbnail((594, 376), Image.Resampling.LANCZOS)
        sheet.paste(panel, (x + (600-panel.width)//2, y))
        draw.text((x+24, y+379), title, font=font, fill="#25282b")
    output = BytesIO()
    sheet.save(output, format="JPEG", quality=91, optimize=True)
    write_file(parts_folder / "workshop_tools_render.jpg", output.getvalue())


if __name__ == "__main__":
    main(**cli_options())
