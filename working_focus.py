"""Render the catalogue cover from published meshes and dimension drawings."""
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import resvg_py

from helper.blender.pipeline import instance
from tool_catalogue import ROOT, read_yaml, write_file
from tool_presentation import layout


def print_texture(**kwargs):
    drawing = kwargs["drawing"]
    width = kwargs.get("width", 3000)
    ink_gain = kwargs.get("ink_gain", 0.19)
    # The reduction to a small area of the final frame loses the finest ink.
    # Increase line weights on the texture only. Keep the original SVG at scale.
    svg = re.sub(
        r'stroke-width="([0-9.]+)"',
        lambda match: f'stroke-width="{float(match[1]) + ink_gain:.3f}"',
        drawing.read_text(encoding="utf-8"),
    )
    return resvg_py.svg_to_bytes(
        svg_string=svg.replace('font-weight="400"', 'font-weight="600"'),
        width=width,
        dpi=96,
        background=layout.PAPER,
    )


def prepare(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    stage = Path(kwargs["stage"])
    config = kwargs.get("config") or read_yaml(root / "config/focus.yaml")
    preview = kwargs.get("preview", False)
    paper_width = kwargs.get("paper_width", 3000)
    items = []
    for item in config["items"]:
        identifier = item["part"]
        folder = root / "parts" / identifier
        part = read_yaml(folder / "working.yaml")
        if part["oomp_id"] != identifier:
            raise ValueError(f"Incorrect focus input for {identifier}")
        mesh = instance(
            path=folder / "three_d_model/working.glb",
            rotation_deg=[0, 180 if item.get("flip_side") else 0, item["turn_deg"]],
            material=item.get("material"),
        )
        sheet = item.get("sheet")
        if sheet:
            texture = stage / f"{identifier}.png"
            drawing = folder / "working_a4.svg"
            texture.write_bytes(print_texture(drawing=drawing, width=paper_width))
            sheet = {
                **sheet,
                "texture": str(texture),
            }
        items.append({
            "name": part.get("print_title") or part["title"],
            "mesh": mesh,
            "centre_mm": item["centre_mm"],
            "bevel_mm": part.get("blender", {}).get("bevel_mm", 0.24),
            "sheet": sheet,
        })
    return {
        **config,
        "width": config["width"] // 2 if preview else config["width"],
        "height": config["height"] // 2 if preview else config["height"],
        "samples": 5 if preview else config["samples"],
        "stage": str(stage),
        "accent": layout.ACCENT,
        "items": items,
    }


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT)).resolve()
    preview = kwargs.get("preview", False)
    executable = kwargs.get("blender") or os.getenv("BLENDER_EXE") or "blender"
    cache = root / "build/focus"
    destination = cache if preview else root / "output/focus"
    cache.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        stage = Path(tmp)
        job = prepare(stage=stage, **kwargs)
        spec = stage / "scene.json"
        spec.write_text(json.dumps(job, allow_nan=False), encoding="utf-8")
        log = cache / "blender.log"
        with log.open("w", encoding="utf-8") as output:
            result = subprocess.run([
                executable, "--background", "--factory-startup", "--python-exit-code", "1",
                "--python", str(ROOT / "components/render_focus.py"), "--", str(spec),
            ], stdout=output, stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(f"Focus render failed. See {log}")
        for name in ("focus.png", "focus.blend"):
            write_file(destination / name, (stage / name).read_bytes())
    print(destination / "focus.png")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Quick proof in build/focus")
    main(**vars(parser.parse_args()))
