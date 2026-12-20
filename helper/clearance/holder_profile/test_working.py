from pathlib import Path
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class ExampleTests(unittest.TestCase):
    def test_example(self):
        folder = Path(__file__).parent
        values = read(folder / "examples/01_typical/input.yaml")
        helper = registry().require("clearance/holder_profile")
        result = helper.run(**values)
        self.assertIn("Holder clearance profile", result)
        with self.assertRaises(ValueError):
            helper.run(**values, misspelled_input=True)
