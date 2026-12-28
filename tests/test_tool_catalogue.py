"""Regressions for composite holders, archive identities and editable models."""
from pathlib import Path

import pytest
import trimesh
import yaml
from PIL import Image

import working
import working_oomp
import working_review
import tool_catalogue
from tool_catalogue import ROOT, read_yaml, records
from working_oomp_populate import holder_members
from working_tool_declarations import get_tools


def test_short_windows_preview_lock_keeps_previous_file(tmp_path, monkeypatch):
    path = tmp_path / "preview.png"
    path.write_bytes(b"previous")
    replace = tool_catalogue.os.replace
    attempts = []

    def retry_once(source, target):
        attempts.append(target)
        assert path.read_bytes() == b"previous"
        if len(attempts) == 1:
            error = PermissionError("Preview in use")
            error.winerror = 32
            raise error
        replace(source, target)

    monkeypatch.setattr(tool_catalogue.os, "replace", retry_once)
    tool_catalogue.write_file(path, b"updated")
    assert attempts == [path, path]
    assert path.read_bytes() == b"updated"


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


def test_ryobi_populate_and_publication(tmp_path):
    options = {
        "root": tmp_path,
        "reference_root": ROOT / "source_file/tool_references",
        "filter": "ryobi",
    }
    working.main(**options)
    expected = {
        "r18pd3": [195,210,76],
        "r18glu": [168,207.995,72],
        "rb18l13": [135,81,88],
        "rb18l50": [135,81,105],
    }
    guide = (tmp_path / "parts/CORDLESS_TOOL_TAXONOMY.md").read_text(encoding="utf-8")
    for folder, part in records(**options):
        model = part["taxonomy_15"]
        assert part["taxonomy_4"] == "18_volt_ryobi_one_plus"
        assert folder.name in guide
        populated = read_yaml(tmp_path / "parts_source" / folder.name / "working.yaml")
        assert part["oobb_details"]["segments"] == populated["oobb_details"]["segments"]
        for view in part["workshop_views"].values():
            assert (folder / view["file"]).is_file()
        mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
        assert mesh.is_volume
        assert mesh.extents.tolist() == pytest.approx(expected.pop(model),abs=0.002)
        for asset in ("working.svg","working_a4.svg","outline.svg","label_drawer.svg"):
            assert (folder / asset).stat().st_size > 100
        drawing = (folder / "working_a4.svg").read_text(encoding="utf-8")
        if model.startswith("rb"):
            assert "POST AND CATCHES" in drawing and "THUMB RELEASE" not in drawing
        elif model == "r18glu":
            assert "Inlet to tip" in drawing and "197 HEAD" not in drawing
    assert not expected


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
        model = part["taxonomy_15"]
        lengths = {
            "dcf85m": 100,
            "dcf787": 137,
            "dcd778": 197,
        }
        if model in lengths:
            assert part["oobb_details"]["run_scad"]
            assert part["model_kind"] == "cordless_driver"
            assert part["helpers"]["dimension"] == "dimension/cordless_driver"
            assert part["helpers"]["three_d"] == "three_d/cordless_driver"
            assert part["parameters"]["body_length_mm"] == lengths[model]
            assert part.get("run_blender", True)
            for name in ("working_a4", "working", "label_drawer", "outline"):
                assert (folder / (name + ".svg")).is_file()
            assert trimesh.load_mesh(folder / "three_d_model/working.stl").is_volume
            assert not (folder / "review.png").exists()
            if model in ("dcf85m", "dcf787"):
                sheet_text = (folder / "working_a4.svg").read_text(encoding="utf-8")
                components = part["oobb_details"]["segments"]
                cap = next(item for item in components if item["name"] == "Rear cap")
                shoe = next(item for item in components if item["name"] == "Battery shoe")
                if model == "dcf787":
                    assert all(label in sheet_text for label in ("57.5 REAR", "67 BASE", "137 OVERALL"))
                    assert cap["r2"]*2 == 57.5
                    surround = next(item for item in components if item["name"] == "Foot surround")
                    across = [v[2] for v in surround["vertices"]]
                    assert max(across) - min(across) == 67
                    assert sum(c["name"].startswith("LED ") for c in components) == 1
                    assert part["specifications"]["type"] == 1
                else:
                    assert all(label in sheet_text for label in ("63 REAR", "77 BASE", "104 OVERALL"))
                    for component, width in ((cap, 63), (shoe, 77)):
                        across = [v[2] for v in component["vertices"]]
                        assert max(across) - min(across) == width
                for item in part["workshop_views"].values():
                    source = ROOT / "config/part_details" / folder.name / item["file"]
                    assert (folder / item["file"]).read_bytes() == source.read_bytes()
                for name in part["review_sheet"]["views"]:
                    path = folder / "three_d_model" / (name + ".png")
                    Image.new("RGB", (20, 20), "grey").save(path)
                working_review.publish(folder=folder, part=part)
                with Image.open(folder / "review.png") as sheet:
                    assert sheet.size == (1800, 1350)
                    sheet.verify()
                with Image.open(folder / "comparison.png") as sheet:
                    assert sheet.size == (2160, 1620)
                    sheet.verify()
        elif model in ("dcbp318", "dcbp518", "dcb546", "dcb547", "dcb548"):
            expected_geometry = {
                "dcbp318": (120, 77, 55),
                "dcbp518": (132, 85, 64),
                "dcb546": (123, 82, 91),
                "dcb547": (138, 86, 98),
                "dcb548": (138, 86, 98),
            }
            assert part["model_kind"] == "battery_pack"
            assert part["oobb_details"]["run_scad"] and part["run_blender"]
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and len(mesh.split()) == 1
            assert mesh.extents.tolist() == pytest.approx(expected_geometry[model])
            if model.startswith("dcb5"):
                assert part["parameters"]["gauge_end"] == "front"
                assert part["parameters"]["capacity_ah"] == 3 * part["parameters"]["capacity_54v_ah"]
            for name in ("working_a4", "working", "label_drawer", "outline"):
                assert (folder / (name + ".svg")).is_file()
        elif model == "dcbp034":
            assert part["model_kind"] == "battery_pack"
            assert part["parameters"]["case_variant"] == "powerstack"
            assert part["parameters"]["capacity_ah"] == 1.7
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and mesh.extents.tolist() == pytest.approx([107, 65, 57])
        elif model == "dcb187":
            assert part["model_kind"] == "battery_pack"
            assert part["parameters"]["case_variant"] == "mid_xr"
            assert part["parameters"]["capacity_ah"] == 3
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and mesh.extents.tolist() == pytest.approx([132, 84, 57])
        elif model == "dcb185":
            assert part["model_kind"] == "battery_pack"
            assert part["parameters"]["compact_artwork"] == "legacy"
            assert part["parameters"]["gauge_present"] is False
            assert part["parameters"]["capacity_ah"] == 1.3
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and mesh.extents.tolist() == pytest.approx([110, 80, 45])
        elif model == "dcb181":
            assert part["model_kind"] == "battery_pack"
            assert part["parameters"]["gauge_present"] is False
            assert part["parameters"]["capacity_ah"] == 1.5
            assert part["specifications"]["nominal_energy_wh"] == 27
            assert not any(item["name"].startswith("Indicator ") for item in part["oobb_details"]["segments"])
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and mesh.extents.tolist() == pytest.approx([110, 80, 45])
        elif model == "dcb183":
            assert part["model_kind"] == "battery_pack"
            assert part["oobb_details"]["run_scad"] and part["run_blender"]
            assert part["parameters"]["case_variant"] == "compact_xr"
            assert part["parameters"]["capacity_ah"] == 2
            assert part["specifications"]["nominal_energy_wh"] == 36
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and len(mesh.split()) == 1
            assert mesh.extents.tolist() == pytest.approx([115, 80, 48])
            for name in ("working_a4", "working", "label_drawer", "outline"):
                assert (folder / (name + ".svg")).is_file()
        elif model == "dcb184":
            assert part["model_kind"] == "battery_pack"
            assert part["oobb_details"]["run_scad"] and part["run_blender"]
            assert part["parameters"]["case_variant"] == "full_badge"
            assert part["parameters"]["capacity_ah"] == 5
            assert part["specifications"]["nominal_energy_wh"] == 90
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and len(mesh.split()) == 1
            assert mesh.extents.tolist() == pytest.approx([115, 80, 68])
            for name in ("working_a4", "working", "label_drawer", "outline"):
                assert (folder / (name + ".svg")).is_file()
        elif model == "dcb182":
            assert part["model_kind"] == "battery_pack"
            assert part["oobb_details"]["run_scad"] and part["run_blender"]
            spec = part["specifications"]
            assert spec["type"] == 2
            assert spec["capacity_18v_ah"] == part["parameters"]["capacity_ah"] == 4
            assert spec["nominal_energy_wh"] == 18 * spec["capacity_18v_ah"]
            for name in ("working_a4", "working", "label_drawer", "outline"):
                assert (folder / (name + ".svg")).is_file()
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and len(mesh.split()) == 1
            assert mesh.extents.tolist() == pytest.approx([115, 80, 68])
            assert len(part["workshop_views"]) == 5
            for item in part["workshop_views"].values():
                source = ROOT / "config/part_details" / folder.name / item["file"]
                assert (folder / item["file"]).read_bytes() == source.read_bytes()
            for name in part["blender"]["views"]:
                path = folder / "three_d_model" / (name + ".png")
                Image.new("RGB", (20, 20), "grey").save(path)
            working_review.publish(folder=folder, part=part)
            for name, size in (("review", (1800, 1350)), ("comparison", (2160, 1620))):
                with Image.open(folder / (name + ".png")) as sheet:
                    assert sheet.size == size
                    sheet.verify()
        elif model == "fk_xbj":
            assert part["oobb_details"]["run_scad"] and part["run_blender"]
            assert part["model_kind"] == "trim_router"
            assert part["parameters"]["nameplate"] == "GGEEBOOD"
            assert len(part["workshop_views"]) == 6
            mesh = trimesh.load_mesh(folder / "three_d_model/working.stl")
            assert mesh.is_volume and len(mesh.split()) == 1
            assert mesh.extents[[0,2]].tolist() == pytest.approx([88,171])
            for name in ("working_a4", "working", "label_drawer", "outline"):
                assert (folder / (name + ".svg")).is_file()
            for item in part["workshop_views"].values():
                assert (folder / item["file"]).is_file()
            for name in part["blender"]["views"]:
                path = folder / "three_d_model" / (name + ".png")
                Image.new("RGB", (20, 20), "grey").save(path)
            working_review.publish(folder=folder, part=part)
            with Image.open(folder / "comparison.png") as sheet:
                assert sheet.size == (2160, 1620)
                sheet.verify()
            assert "Not to scale" in (folder / "measurement.svg").read_text(encoding="utf-8")
            assert "measurement.svg" in (folder / "README.md").read_text(encoding="utf-8")
        else:
            assert not part["oobb_details"]["run_scad"]
            allowed = {"README.md", "working.yaml"}
            assert {path.name for path in folder.iterdir()} == allowed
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

