import unittest
import yaml

from helper._framework.discovery import registry
from helper._framework.validation import read
from tool_model import build_mesh, solids


class CordlessDriver(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/cordless_driver")
        self.values = read(self.helper.examples[0])

    def test_one_plus_dimensions(self):
        values = read(self.helper.examples[2])
        parts = self.helper.run(**values)
        self.assertEqual(parts, yaml.safe_load(yaml.safe_dump(parts)))
        mesh = build_mesh(segments=parts)
        self.assertEqual(mesh.extents.tolist(), [195,210,76])
        items = dict(zip((p["name"] for p in parts),solids(segments=parts)))
        for name,width in (("Rear cap",54),("Shoe rim",76)):
            bounds = items[name].bounding_box()
            self.assertAlmostEqual(bounds[5]-bounds[2],width)
        shoe = items["Shoe rim"].bounding_box()
        self.assertEqual(shoe[4]-shoe[1],130)
        knurl = [m.bounding_box() for label,m in items.items() if label.startswith("Knurl ")]
        self.assertEqual(max(b[5] for b in knurl)-min(b[2] for b in knurl),44)
        self.assertEqual(items["Chuck nose"].bounding_box()[4],210)

    def test_impact_shoe_overhang(self):
        mesh = build_mesh(segments=self.helper.run(**self.values))
        self.assertTrue(mesh.is_volume)
        self.assertEqual(mesh.extents.tolist(), [200, 108, 60])

    def test_long_chuck(self):
        self.values.update(
            interface="chuck",
            body_length_mm=209,
            motor_end_mm=89,
            drive_mm=13,
            grip_shift_mm=18,
        )
        mesh = build_mesh(segments=self.helper.run(**self.values))
        self.assertTrue(mesh.is_volume)
        self.assertEqual(mesh.extents.tolist(), [200, 209, 60])

    def test_short_chuck(self):
        self.values["interface"] = "chuck"
        with self.assertRaisesRegex(ValueError, "Insufficient length"):
            self.helper.run(**self.values)

    def test_single_light(self):
        values = read(self.helper.examples[1])
        segments = self.helper.run(**values)
        self.assertEqual(segments, yaml.safe_load(yaml.dump(segments)))
        mesh = build_mesh(segments=segments)
        self.assertEqual(mesh.extents.tolist(), [197, 137, 67])
        lamps = [s for s in segments if s["name"].startswith("LED ")]
        cap = next(s for s in segments if s["name"] == "Rear cap")
        self.assertEqual(len(lamps), 1)
        self.assertGreater(lamps[0]["pos"][0], cap["pos"][0])
        self.assertEqual(2*cap["r2"], 57.5)
        values["interface"] = "chuck"
        with self.assertRaisesRegex(ValueError, "hex drive"):
            self.helper.run(**values)
