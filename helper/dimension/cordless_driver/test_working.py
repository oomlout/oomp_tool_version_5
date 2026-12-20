import unittest
from xml.etree import ElementTree

from shapely import LineString, box

from helper.dimension.cordless_driver.working import visible_seams
from helper._framework.discovery import registry
from helper._framework.validation import read


class CordlessViews(unittest.TestCase):
    def test_dimensions(self):
        helper = registry().require("dimension/cordless_driver")
        values = read(helper.examples[0])
        standalone = helper.run(**values)
        ElementTree.fromstring(standalone)
        self.assertIn("Head length   100 mm", standalone)
        self.assertIn("Model span   108 mm", standalone)
        drawing = helper.run(**values, paper="a4")
        ElementTree.fromstring(drawing)
        self.assertIn("100 HEAD", drawing)
        self.assertIn("108 OVERALL", drawing)
        self.assertIn("1:2", drawing)

    def test_owner_measured_length_is_not_labelled_published(self):
        helper = registry().require("dimension/cordless_driver")
        values = read(helper.examples[0])
        values["part"]["measurement_basis"] = {"head": "owner_measured"}
        drawing = helper.run(**values, paper="a4")
        self.assertIn("Measured length", drawing)
        self.assertNotIn("Published length", drawing)

    def test_filtered_detail_keeps_envelope(self):
        helper = registry().require("dimension/cordless_driver")
        values = read(helper.examples[0])
        values["part"]["side_detail_patterns"] = ["Quick release collar"]
        svg = helper.run(**values, paper="a4")
        self.assertIn("108 OVERALL", svg)
        self.assertIn("100 HEAD", svg)
        self.assertIn('class="seam"', svg)
        values["part"]["side_detail_patterns"] = ["No such part"]
        with self.assertRaisesRegex(ValueError, "No components"):
            helper.run(**values)

    def test_foreground_hides_rear_edges_and_outer_edge_is_not_repeated(self):
        outline = box(0, 0, 40, 40)
        back = box(0, 8, 25, 25)
        front = box(13, 12, 32, 31)
        lines = visible_seams(boundary=outline, layers=[back, front])
        strokes = [LineString(line) for line in lines]
        self.assertTrue(any(line.equals(front.boundary) for line in strokes))
        self.assertTrue(any(line.intersects(box(4, 7, 9, 9)) for line in strokes))
        for line in strokes:
            self.assertFalse(line.intersects(front.buffer(-0.1)))
            self.assertFalse(line.intersects(outline.boundary))
