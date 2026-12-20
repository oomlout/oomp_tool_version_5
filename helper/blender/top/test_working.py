import unittest

from helper._framework.discovery import registry


class TestCamera(unittest.TestCase):
    def test_underside(self):
        helper = registry().require("blender/top")
        bottom = helper.run(eye=[0,0.001,-1], transparent=True)
        self.assertTrue(all(position[2]<0 for position,_,_ in bottom["lights"]))
        with self.assertRaisesRegex(ValueError,"floor"):
            helper.run(eye=[0,0,-1])

    def test_camera(self):
        helper = registry().require("blender/top")
        result = helper.run()
        self.assertEqual(result["eye"], [0, 0, 1])
        self.assertEqual(result["spread"], 0)
        self.assertEqual(result["transparent"], False)
        with self.assertRaises(ValueError):
            helper.run(eye=[0, 0, 0])
        with self.assertRaises(ValueError):
            helper.run(margin=0.9)
