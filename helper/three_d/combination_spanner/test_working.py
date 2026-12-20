from pathlib import Path
import unittest

from helper._framework.discovery import registry
from helper._framework.validation import read


class ExampleTests(unittest.TestCase):
    def test_example(self):
        folder = Path(__file__).parent
        values = read(folder / "examples/01_typical/input.yaml")
        helper = registry().require("three_d/combination_spanner")
        result = helper.run(**values)
        from tool_model import solids
        self.assertTrue(result)
        for solid in solids(segments=result):
            self.assertGreater(solid.volume(), 0)
        with self.assertRaises(ValueError):
            helper.run(**values, misspelled_input=True)
