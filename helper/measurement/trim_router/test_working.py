import unittest
from xml.etree import ElementTree

from .working import action


class Worksheet(unittest.TestCase):
    def test_unknown_values(self):
        part = {
            "print_title": "A & B",
        }
        svg = action(part=part)
        ElementTree.fromstring(svg)
        self.assertIn("Not to scale", svg)
        self.assertEqual(svg.count(">mm<"), 6)
