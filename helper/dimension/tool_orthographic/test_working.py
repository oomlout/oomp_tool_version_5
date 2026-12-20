from pathlib import Path
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class ExampleTests(unittest.TestCase):
    def test_example(self):
        folder = Path(__file__).parent
        values = read(folder / "examples/01_typical/input.yaml")
        helper = registry().require("dimension/tool_orthographic")
        result = helper.run(**values)
        self.assertIn("120 mm", result)
        sheet = helper.run(**values, paper="a4")
        self.assertIn('width="297mm"', sheet)
        self.assertIn('class="dimension"', sheet)
        with self.assertRaises(ValueError):
            helper.run(**values, misspelled_input=True)
