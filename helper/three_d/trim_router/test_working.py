import unittest

import numpy as np

from helper._framework.discovery import registry
from helper._framework.validation import read
from tool_model import build_mesh, coloured_scene, scad_source, solids


class TestRouter(unittest.TestCase):
    def test_measuring_surfaces(self):
        helper = registry().require("three_d/trim_router")
        values = read(helper.examples[0])
        sections = helper.run(**values)
        boxes = {s["name"]: piece.bounding_box() for s,piece in
                 zip(sections, solids(segments=sections), strict=True)}
        self.assertEqual(len(boxes),len(sections))
        self.assertAlmostEqual(boxes["Shell 1"][3]-boxes["Shell -1"][0],values["shoe_width_mm"])
        self.assertAlmostEqual(boxes["Pad 1 1"][3]-boxes["Pad -1 1"][0],values["sleeve_diameter_mm"])
        plate = boxes["Sole"]
        self.assertAlmostEqual(plate[3]-plate[0],values["base_width_mm"])
        self.assertAlmostEqual(plate[4]-plate[1],values["base_depth_mm"])
        self.assertEqual(plate[2],0)
        mesh = build_mesh(segments=sections)
        self.assertTrue(mesh.is_volume)
        self.assertAlmostEqual(mesh.extents[2],values["height_mm"])
        self.assertEqual(len(mesh.split()),1)

    def test_long_shoe_adjustment(self):
        helper = registry().require("three_d/trim_router")
        values = read(helper.examples[0])
        for length in (values["shoe_depth_mm"], helper.data["inputs"]["shoe_depth_mm"]["max"]):
            with self.subTest(length=length):
                sections = helper.run(**dict(values, shoe_depth_mm=length))
                boxes = {s["name"]: piece.bounding_box() for s, piece in
                         zip(sections, solids(segments=sections), strict=True)}
                rear = boxes["Bridge"][4]
                self.assertAlmostEqual(rear - boxes["Bridge"][1], length-9)
                self.assertAlmostEqual(rear - boxes["Pod"][1], length)
                self.assertAlmostEqual(rear - boxes["Power line"][1], length+0.7)
                self.assertAlmostEqual(boxes["Shell 1"][3]-boxes["Shell -1"][0], values["shoe_width_mm"])

    def test_translucent_sole(self):
        helper = registry().require("three_d/trim_router")
        sections = helper.run(**read(helper.examples[0]))
        sole = next(item for item in sections if item["name"] == "Sole")
        self.assertEqual(len(sole["holes"]),5)
        self.assertIn(f', {sole["opacity"]}])',scad_source(segments=[sole]))
        scene = coloured_scene(segments=[sole],transform=np.eye(4))
        finish = scene.geometry["Sole"].visual.material
        self.assertEqual(finish.alphaMode,"BLEND")
        self.assertLess(finish.baseColorFactor[3],255)
