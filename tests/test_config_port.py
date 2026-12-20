"""Port checks use an isolated source and destination. No printer jobs are sent."""
from pathlib import Path
from shutil import copy2
from xml.etree import ElementTree

import pytest
import yaml

import working
from helper._framework.discovery import registry
from part_details import create_definition, definition_id, load_definitions
from tool_catalogue import ROOT, read_yaml
from webserver.app import create_app
from webserver.services.file_actions import shortcut_design


def test_config_is_authoritative(tmp_path):
    source = create_definition(tmp_path, {
        "taxonomy_1": "tool",
        "taxonomy_2": "test",
        "taxonomy_15": "8692",
    })
    assert len(load_definitions(tmp_path)) == 1
    for text in ("taxonomy_1: wrong", "taxonomy_1: tool\ntaxonomy_1: tool",
                 "taxonomy_1: tool\ntaxonomy_16: invalid", "taxonomy_1: tool\ntaxonomy_2: 1234"):
        source.write_text(text)
        with pytest.raises(ValueError):
            load_definitions(tmp_path)


def test_tool_config_roundtrip(tmp_path):
    for name in ("config_ui.yaml", "config_form.yaml"):
        copy2(ROOT / name, tmp_path / name)
    options = {
        "TESTING": True,
        "REPO_ROOT": tmp_path,
        "SECRET_KEY": "local-test",
        "PRELOAD_PARTS": 0,
    }
    client = create_app(options).test_client()
    assert b"three_d/bounding_box" in client.get("/add").data
    with client.session_transaction() as session:
        token = session["csrf_token"]
    fields = {
        "csrf_token": token,
        "family": "tool",
        "taxonomy_2": "stapler",
        "taxonomy_15": "8692",
        "title": "Test stapler",
        "model_kind": "box",
        "parameters": "dimensions_mm: [155, 100, 24]",
        "a4": "on",
        "standalone": "on",
        "label": "label/drawer",
    }
    assert client.post("/add", data=fields).status_code == 302
    source = tmp_path / "config/part_details/tool_stapler_8692/working.yaml"
    source.write_text("# Keep this comment\n" + source.read_text())
    assert b"already exists" in client.post("/add", data=fields).data
    battery = {
        "csrf_token": token,
        "family": "battery",
        "model_label": "DCB546",
        "capacity_18v_ah": "6",
        "capacity_54v_ah": "2",
    }
    assert client.post("/add", data=battery).status_code == 302
    assert len(load_definitions(tmp_path)) == 2

    # Build against this definition with the corresponding empty holder snapshot.
    refs = tmp_path / "source_file/tool_references"
    refs.mkdir(parents=True)
    (refs / "legacy.yaml").write_text("{}")
    (refs / "holder_v5.yaml").write_text("layouts: {}\nprofiles: {}")
    working.main(root=tmp_path)
    folder = tmp_path / "parts" / source.parent.name
    assert (folder / "working_a4.svg").exists()
    assert not (folder / "outline.svg").exists()
    svg = ElementTree.parse(folder / "label_drawer.svg").getroot()
    assert svg.get("width") == "76.2mm"
    client = create_app(options).test_client()
    path = "/parts/" + folder.name
    page = client.get(path)
    assert b"Save drawing settings" in page.data
    with client.session_transaction() as session:
        token = session["csrf_token"]
    reply = client.patch(path + "/manual", json={"field": "note", "value": "Checked"},
                         headers={"X-CSRF-Token": token})
    assert reply.status_code == 200
    assert client.post(path + "/outputs", data={"csrf_token": token, "outline": "on"}).status_code == 302
    assert source.read_text().startswith("# Keep this comment")
    assert not (folder / "working_manual.yaml").exists()
    working.main(root=tmp_path, filter="stapler")
    assert read_yaml(folder / "working.yaml")["note"] == "Checked"
    assert (folder / "outline.svg").exists()
    assert not (folder / "working_a4.svg").exists()
    assert not (folder / "label_drawer.svg").exists()
    assert b"Checked" in client.get(path).data


def test_tool_helper_coverage():
    for definition in load_definitions(ROOT):
        identifier = definition_id(definition)
        part = read_yaml(ROOT / "parts" / identifier / "working.yaml")
        assert part["id"] == identifier
        if part["model_kind"] == "catalogue":
            assert not part["oobb_details"]["segments"]
            continue
        selected, _ = registry().select("three_d", definition)
        assert selected.key == definition["helpers"]["three_d"]
        for name in ("working.svg", "working_a4.svg", "outline.svg", "label_drawer.svg"):
            ElementTree.parse(ROOT / "parts" / identifier / name)
    designs = {
        "a4": "working_a4.svg",
        "drawer": "label_drawer.svg",
    }
    assert shortcut_design(designs, "A4") == "working_a4.svg"
    assert shortcut_design(designs, "L32") == "label_drawer.svg"
    assert shortcut_design(designs, "L64") is None
