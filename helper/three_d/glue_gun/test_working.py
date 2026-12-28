from math import dist
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
from tool_model import build_mesh, solids


class GlueGun(unittest.TestCase):
    def test_axis_and_foot(self):
        helper = registry().require("three_d/glue_gun")
        values = read(helper.examples[0])
        parts = helper.run(**values)
        named = dict(zip((part["name"] for part in parts),solids(segments=parts)))
        mesh = build_mesh(segments=parts)
        self.assertEqual(mesh.extents[[0,2]].tolist(), [168,72])
        self.assertAlmostEqual(mesh.extents[1],208,places=1)
        foot = named["Shoe rim"].bounding_box()
        self.assertEqual(foot[4]-foot[1],131)
        shell = named["Heater shell"].bounding_box()
        self.assertEqual(shell[5]-shell[2],47)
        root = named["Nozzle root"].bounding_box()
        self.assertEqual(root[5]-root[2],20)
        inlet = next(p for p in parts if p["name"]=="Feed inlet")
        tip = next(p for p in parts if p["name"]=="Nozzle tip")
        self.assertAlmostEqual(dist(inlet["pos"],tip["pos"])+tip["h"],197)
        self.assertGreater(tip["pos"][0],inlet["pos"][0])
