from pathlib import Path
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class ExampleTests(unittest.TestCase):
    def test_example(self):
        folder = Path(__file__).parent
        values = read(folder / "examples/01_typical/input.yaml")
        helper = registry().require("photo/measurement_overlay")
        result = helper.run(**values)
        self.assertIn("120 mm", result["measurements.md"])
        self.assertIn("example.jpg", result["photo_overlay.svg"])
        with self.assertRaises(ValueError):
            helper.run(**values, misspelled_input=True)
