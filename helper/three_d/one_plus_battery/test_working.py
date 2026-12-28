import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read
from tool_model import build_mesh, solids


class OnePlus(unittest.TestCase):
    def test_tower_and_cases(self):
        helper = registry().require("three_d/one_plus_battery")
        for example,height,windows in zip(helper.examples,[88,105],[0,4],strict=True):
            with self.subTest(height=height):
                parts = helper.run(**read(example))
                mesh = build_mesh(segments=parts)
                self.assertEqual(mesh.extents.tolist(),[135,81,height])
                items = dict(zip((p["name"] for p in parts),solids(segments=parts)))
                post = items["Post"].bounding_box()
                landing = items["Landing"].bounding_box()
                self.assertEqual(post[5]-landing[5],44)
                self.assertEqual(post[3]-post[0],32)
                self.assertEqual(post[4]-post[1],27)
                self.assertEqual(sum(s.startswith("Window ") for s in items),windows)
                self.assertEqual("Test button" in items,bool(windows))
                for sign in (-1,1):
                    self.assertEqual(items[f"Latch rib 3 {sign}"].bounding_box()[4 if sign>0 else 1],sign*40.5)
