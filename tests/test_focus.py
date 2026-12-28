"""Keep the workbench rebuild tied to the real catalogue and its drawing stage."""
from pathlib import Path

from PIL import Image

import working
import working_blender
import working_focus
from tool_catalogue import ROOT


def test_workbench_inputs(tmp_path):
    job = working_focus.prepare(stage=tmp_path, paper_width=594)
    identifiers = set()
    prints = set()
    for item in job["items"]:
        path = Path(item["mesh"]["path"])
        assert path.name == "working.glb" and path.is_file()
        assert path.parents[2] == ROOT / "parts"
        identifier = path.parents[1].name
        identifiers.add(identifier)
        if item["sheet"]:
            texture = Path(item["sheet"]["texture"])
            assert texture.stem == identifier
            with Image.open(texture) as printout:
                assert printout.size == (594, 420)
                assert printout.convert("L").getextrema() == (0, 255)
            prints.add(identifier.split("_")[-1])
    assert prints == {"dcf787", "dcb548"}
    assert len(identifiers) == len(job["items"])
    assert {name.split("_")[-1] for name in identifiers} == {
        "dcd778", "dcf787", "dcf85m", "dcb184", "dcbp034", "dcb548",
    }
    for item in job["items"]:
        model = Path(item["mesh"]["path"]).parents[1].name.split("_")[-1]
        assert item["mesh"]["rotation_deg"][1] == (0 if model.startswith("dcb") else 180)


def test_workbench_render_selection(monkeypatch):
    calls = []
    monkeypatch.setattr(working_blender, "main", lambda **kwargs: calls.append("parts"))
    monkeypatch.setattr(working_focus, "main", lambda **kwargs: calls.append("scene"))
    working.run(render_blender=True, filter="dcb184")
    working.run(render_focus=True)
    working.run(render_blender=True)
    assert calls == ["parts", "scene", "parts", "scene"]
