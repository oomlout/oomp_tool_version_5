"""Test contact sheets with a partial build and an incomplete Blender pair."""
from PIL import Image

from tool_catalogue import write_file, write_yaml
from working_contact_sheets import collect, layout, main, DRAWING, STUDIO, TOP


def test_contact_sheets(tmp_path):
    ids = ["box_10", "box_2", "pocket", "pending", "catalogue", "unbuilt"]
    write_file(tmp_path / "parts_source/catalogue.txt", "\n".join(ids))
    for name, kind in zip(ids, ("box", "box", "holder_envelope", "marker", "catalogue")):
        folder = tmp_path / "parts" / name
        part = {
            "title": name,
            "model_kind": kind,
            "md5_6": "123456",
            "oobb_details": {
                "segments": [],
            },
        }
        write_yaml(folder / "working.yaml", part)
        write_file(folder / DRAWING, '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="20"><circle r="5"/></svg>')
        (folder / STUDIO).parent.mkdir()
        for asset in (STUDIO, TOP):
            if name == "pending" and asset == TOP:
                continue
            Image.new("RGB", (20, 10), "red").save(folder / asset)

    groups = collect(root=tmp_path)
    assert [item["title"] for item in groups["rendered"]] == ["box_2", "box_10"]
    assert [item["title"] for item in groups["drawings"]] == ["pending"]
    assert [item["title"] for item in groups["clearance"]] == ["pocket"]
    sheets, parts = layout(groups=groups)
    assert len(sheets) == 5
    assert [item["page"] for item in parts] == [6, 7, 8, 9]
    assert [item["back"] for item in parts] == ["drawings", "drawings", "next", "clearances"]
    path = main(root=tmp_path, make_previews=False)
    assert path.read_bytes().startswith(b"%PDF")


def test_second_sheet_returns_to_its_own_grid():
    groups = {
        "rendered": [],
        "drawings": [],
        "clearance": [],
    }
    for i in range(19):
        groups["rendered"].append({
            "title": str(i),
        })
    sheets, parts = layout(groups=groups)
    assert len(sheets) == 6
    assert [len(sheet["items"]) for sheet in sheets[:2]] == [12, 7]
    assert parts[-1]["back"] == "drawings_2"
    assert parts[-1]["page"] == 25
