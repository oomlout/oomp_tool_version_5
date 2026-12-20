import unittest
from xml.etree import ElementTree

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestBatteryDrawing(unittest.TestCase):
    def test_views(self):
        helper = registry().require("dimension/battery_pack")
        values = read(helper.examples[0])
        for paper in ("standalone","a4"):
            svg = helper.run(**values,paper=paper)
            root = ElementTree.fromstring(svg)
            self.assertTrue(root.findall('.//*[@class="seam"]'))
            self.assertIn("115 × 80 × 68",svg)
            if paper=="a4":
                for tag in ("115 LENGTH","80 WIDTH","THUMB RELEASE","50 mm AT 100%","1:2"):
                    self.assertIn(tag,svg)
            else:
                self.assertIn("Slide and latch",svg)

    def test_no_gauge_rear_label(self):
        helper = registry().require("dimension/battery_pack")
        values = read(helper.examples[0])
        params = values["part"]["parameters"]
        params.update(case_variant="compact_xr", compact_artwork="classic",
                      gauge_present=False, length_mm=110, height_mm=45,
                      shoulder_mm=26, capacity_ah=1.5, model_code="DCB181")
        values["part"]["detail_patterns"]["side"] = ["Lower shell", "Shoulder", "Plaque -1"]
        values["part"]["detail_patterns"]["gauge"] = ["Rear housing"]
        values["part"]["detail_patterns"]["release"] = ["Lower shell", "Release hood", "Release paddle"]
        for paper in ("standalone", "a4"):
            svg = helper.run(**values, paper=paper)
            self.assertIn("Rear end" if paper == "standalone" else "REAR END", svg)
            self.assertNotIn("Fuel gauge", svg)
