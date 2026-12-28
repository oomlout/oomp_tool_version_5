import unittest
from xml.etree import ElementTree

from helper._framework.discovery import registry
from helper._framework.validation import read


class TestViews(unittest.TestCase):
    def test_isolated_surfaces(self):
        helper = registry().require("dimension/trim_router")
        inputs = read(helper.examples[0])
        screen = helper.run(**inputs)
        paper = helper.run(**inputs, paper="a4")
        for svg in (screen,paper):
            ElementTree.fromstring(svg)
            for dimension in ("171","75.5","82.5","88"):
                self.assertIn(dimension,svg)
        self.assertIn(">75 mm</text>",screen)
        self.assertIn(">75 SHOE</text>",paper)
        self.assertIn(">82.5</text>",paper)
        self.assertIn('width="297mm"',paper)
