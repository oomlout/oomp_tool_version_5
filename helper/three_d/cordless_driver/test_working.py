import unittest
import yaml

from helper._framework.discovery import registry
from helper._framework.validation import read
from tool_model import build_mesh


class CordlessDriver(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/cordless_driver")
        self.values = read(self.helper.examples[0])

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
