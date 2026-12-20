from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import pymupdf
from PIL import Image, ImageDraw

from working_battery_contact_sheets import drawing_image, publish, scaled_width


class TestBatteryContactSheets(unittest.TestCase):
    def test_physical_scale_uses_length_not_source_pixels(self):
        self.assertEqual(scaled_width(length_mm=100, points_per_mm=1.2), 120)
        self.assertEqual(scaled_width(length_mm=125, points_per_mm=1.2), 150)
        with self.assertRaises(ValueError):
            scaled_width(length_mm=0)

    def test_crop_uses_visible_alpha_bounds(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "side.png"
            image = Image.new("RGBA", (200, 100), (0, 0, 0, 0))
            ImageDraw.Draw(image).rectangle((25, 20, 174, 79), fill=(1, 2, 3, 255))
            image.save(path)
            _, width, height = drawing_image(path=path)
            self.assertEqual((width, height), (150, 60))


    def test_published_sheet_uses_same_scale_for_both_packs(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            items = []
            for index, length in enumerate((100, 125)):
                image_path = root / f"side_{index}.png"
                Image.new("RGBA", (200, 100), (30 + index * 40, 20, 10, 255)).save(image_path)
                item = {
                    "image": image_path,
                    "part": {
                        "model_label": f"TEST{index}",
                        "parameters": {"length_mm": length, "width_mm": 80, "height_mm": 50},
                    },
                }
                items.append(item)
            path = publish(root=root, slug="test", title="Test", items=items,
                           columns=2, points_per_mm=1.2)
            with pymupdf.open(path) as document:
                widths = sorted(info["bbox"][2] - info["bbox"][0]
                                for info in document[0].get_image_info())
                self.assertEqual(len(widths), 2)
                self.assertAlmostEqual(widths[0], 120, places=3)
                self.assertAlmostEqual(widths[1], 150, places=3)
            self.assertTrue(path.with_suffix(".png").is_file())


if __name__ == "__main__":
    unittest.main()
