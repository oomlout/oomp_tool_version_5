"""Regressions for composite holders, archive identities and editable models."""
from pathlib import Path

import pytest
import trimesh
import yaml

import working
import working_oomp
from tool_catalogue import ROOT, read_yaml, records
from working_oomp_populate import holder_members
from working_tool_declarations import get_tools


def test_numbered_taxonomy_and_catalogue_ids():
    legacy_fields = {"classification", "type", "size", "color", "description_main",
                     "description_extra", "manufacturer", "part_number"}
    declared = {}
    for tool in get_tools():
        assert not legacy_fields.intersection(tool)
        values = [tool.get(f"taxonomy_{n}", "") for n in range(1, 16)]
        identifier = "_".join(value for value in values if value)
        assert identifier not in declared
        assert identifier == tool.get("legacy_id", identifier)
        declared[identifier] = values
    for stage in ("parts_source", "parts"):
        found = set()
        for folder, part in records(stage=stage):
            assert not legacy_fields.intersection(part)
            assert [part[f"taxonomy_{n}"] for n in range(1, 16)] == declared[folder.name]
            assert part["oomp_id"] == folder.name
            found.add(folder.name)
        assert found == set(declared)


def test_cordless_populate_and_publication(tmp_path):
    options = {
        "root": tmp_path,
        "reference_root": ROOT / "source_file/tool_references",
        "filter": "dewalt",
    }
    working.main(**options)
    parts = {}
    guide = (tmp_path / "parts/CORDLESS_TOOL_TAXONOMY.md").read_text(encoding="utf-8")
    for folder, part in records(**options):
        assert part["id"] == part["oomp_id"] == folder.name
        assert (tmp_path / "parts_source" / folder.name / "working.yaml").is_file()
        assert f"({folder.name}/README.md)" in guide
        assert (folder / "README.md").is_file()
        assert not part["holders"]
        assert not part["oobb_details"]["run_scad"]
        assert not (folder / "working.svg").exists()
        assert {path.name for path in folder.iterdir()} == {"README.md", "working.yaml"}
        assert "![" not in (folder / "README.md").read_text(encoding="utf-8")
        parts[part["taxonomy_15"]] = part

    expected = {
        "dcb185": 1.3,
        "dcb181": 1.5,
        "dcbp034": 1.7,
        "dcb183": 2,
        "dcb187": 3,
        "dcbp318": 3.5,
        "dcb182": 4,
        "dcb184": 5,
        "dcbp518": 5,
        "dcb546": 6,
        "dcb547": 9,
        "dcb548": 12,
    }
    assert set(parts) == set(expected) | {"dcd778", "dcf787", "dcf85m", "fk_xbj", "dcb1104_gb"}
    for model, capacity in expected.items():
        pack = parts[model]
        assert pack["taxonomy_3"] == "pack"
        assert pack["taxonomy_7"] == ("powerstack" if model.startswith("dcbp") else "")
        assert pack["specifications"]["capacity_18v_ah"] == capacity
        if capacity >= 6:
            assert pack["specifications"]["capacity_54v_ah"] * 3 == capacity
        assert set(pack["battery_platforms"]) <= set(parts["dcb1104_gb"]["battery_platforms"])
    assert parts["dcb1104_gb"]["taxonomy_5"] == "4_amp"
    assert parts["fk_xbj"]["taxonomy_14"] == "geebood"
    assert "battery_platforms" not in parts["fk_xbj"]
    for model in ("dcd778", "dcf787"):
        assert parts[model]["legacy_id"] == parts[model]["id"]


def test_pliers_branches_and_stanley_dimensions():
    pliers = {p["taxonomy_3"]: (folder, p) for folder, p in records(filter="tool_pliers_")}
    for subtype in ("needle_nose", "locking"):
        folder, part = pliers[subtype]
        assert (part["taxonomy_1"], part["taxonomy_2"]) == ("tool", "pliers")
        page = ROOT / "navigation_oomp" / "tool" / "pliers" / subtype / "README.md"
        assert folder.name in page.read_text(encoding="utf-8")
    folder, part = pliers["locking"]
    assert (part["taxonomy_14"], part["taxonomy_15"]) == ("stanley", "fmht0_75467")
    assert part["model_kind"] == "box"
    mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
    assert mesh.is_volume and mesh.extents.tolist() == pytest.approx([75, 180, 22])
    assert mesh.volume == pytest.approx(75 * 180 * 22)


def test_compound_holder_membership():
    stand = holder_members(profile="basic_bench_stand")
    assert stand["tool_wrench_m10"] == 2
    assert "hex_key_4" in stand
    assert "hex_key_5" not in stand
    for profile in ("tool_screwdriver_hex_key_set_small", "tool_screwdriver_hex_key_set_small_reverse"):
        assert len(holder_members(profile=profile)) == 6
    for profile in ("tool_tdpb_glue_stick_prit_medium_knife", "tool_screwdriver_multi_quikpik_200_mm_knife"):
        assert holder_members(profile=profile)["tool_knife_exacto_17mm_black"] == 1
    assert holder_members(profile="quarter_inch", count=8, layered=True)["quarter_inch"] == 15


def test_filtered_build_and_manual_changes(tmp_path):
    options = {
        "root": tmp_path,
        "reference_root": ROOT / "source_file/tool_references",
        "filter": "teeny_turner",
    }
    working.main(**options)
    folders = list((tmp_path / "parts").iterdir())
    assert len(folders) == 1
    part = folders[0]
    record = read_yaml(part / "working.yaml")
    assert record["id"] == record["legacy_id"] == part.name
    assert (part / "drawing.cdr").is_file()
    assert (part / "holder_profile.svg").is_file()
    assert "teeny_turner" in (tmp_path / "HOLDERS.md").read_text(encoding="utf-8")
    assert len((tmp_path / "parts_source/catalogue.txt").read_text().splitlines()) > 1

    manual = {
        "parameters": {
            "lengths_mm": [17, 4, 7, 42],
        },
        "model_note": "Locally measured handle length.",
    }
    (part / "working_manual.yaml").write_text(yaml.safe_dump(manual), encoding="utf-8")
    readme = part / "README.md"
    readme.write_text("My bench notes\n\n" + readme.read_text(encoding="utf-8"), encoding="utf-8")
    working.main(**options)
    mesh = trimesh.load_mesh(part / "three_d_model/working.stl")
    assert mesh.is_volume
    assert mesh.extents.tolist() == pytest.approx([28, 70, 28])
    assert "My bench notes" in readme.read_text(encoding="utf-8")
    assert "Locally measured" in readme.read_text(encoding="utf-8")

    (part / "working_manual.yaml").write_text("taxonomy_2: wrong\n", encoding="utf-8")
    with pytest.raises(ValueError, match="identity field"):
        working_oomp.main(**options)

