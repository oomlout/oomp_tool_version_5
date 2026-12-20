"""Run the real two-instance smoke test with OOMP_BLENDER_TEST=1."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from helper.blender import pipeline
from working_printed_pieces import render_jobs


def write_plate(path):
    vertices = [(x, y, z) for z in (0, 6) for y in (-10, 10) for x in (-20, 20)]
    lines = ["solid plate"]
    for a, b, c, d in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4),
                       (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)):
        for face in ((a, b, c), (a, c, d)):
            lines.extend(["facet normal 0 0 0", "outer loop"])
            for index in face:
                lines.append("vertex %d %d %d" % vertices[index])
            lines.extend(["endloop", "endfacet"])
    path.write_text("\n".join(lines + ["endsolid plate", ""]))


class TestBlender(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "test assembly"
        self.folder.mkdir()
        write_plate(self.folder / "plate.stl")
        objects = []
        objects.append({
            "source": "plate.stl",
            "material": "teal",
        })
        objects.append({
            "source": "plate.stl",
            "material": "yellow",
            "position_mm": [0, 0, 6],
            "explode_mm": [0, 0, 16],
        })
        self.config = {
            "objects": objects,
            "views": {
                "render": "blender/studio",
                "render_top": "blender/top",
                "render_exploded": "blender/exploded",
            },
            "width": 480,
            "height": 320,
            "samples": 4,
        }
        self.part = {
            "blender": self.config,
        }

    def test_recipe(self):
        job = pipeline.job(part=self.part, folder=self.folder)
        self.assertNotEqual(job["objects"][0]["surface"], job["objects"][1]["surface"])
        self.assertEqual(job["views"]["render_top"]["eye"], [0, 0, 1])
        self.assertEqual(job["views"]["render_exploded"]["spread"], 1)
        self.config["objects"].pop()
        with self.assertRaisesRegex(ValueError, "separate objects"):
            pipeline.job(part=self.part, folder=self.folder)

    def test_inactive_and_validation(self):
        self.part["run_blender"] = False
        with patch("subprocess.run") as run:
            pipeline.publish([(self.folder, self.part), (self.folder, {})])
            run.assert_not_called()
        for bad in ("../plate.stl", "missing.glb"):
            self.config["objects"][0]["source"] = bad
            with self.assertRaises(ValueError):
                pipeline.job(part=self.part, folder=self.folder)
        with self.assertRaises(ValueError):
            pipeline.material("blender/top")

    def test_preserve_outputs_on_failure(self):
        target = self.folder / "three_d_model/render.png"
        target.parent.mkdir()
        target.write_bytes(b"previous")
        with patch("shutil.which", return_value="blender"), patch("subprocess.run") as run:
            run.return_value.returncode = 1
            with self.assertRaises(RuntimeError):
                pipeline.publish([(self.folder, self.part)], root=self.folder)
        self.assertEqual(target.read_bytes(), b"previous")

    @unittest.skipUnless(os.getenv("OOMP_BLENDER_TEST"), "Opt in to the Blender executable test")
    def test_render(self):
        import shutil
        import struct

        output = self.folder / "three_d_model"
        pipeline.publish([(self.folder, self.part)], root=self.folder)
        self.assertTrue((output / "working.blend").stat().st_size)
        images = set()
        for view in self.config["views"]:
            data = (output / (view + ".png")).read_bytes()
            self.assertEqual(struct.unpack(">II", data[16:24]), (480, 320))
            images.add(data)
        self.assertEqual(len(images), 3)
        jobs = []
        jobs.append({
            "objects": [[str(self.folder / "plate.stl"), "teal", [0, 0, 0], [0, 0, 0]]],
            "target": str(output / "printed.png"),
            "size": 320,
        })
        render_jobs(jobs, root=self.folder)
        self.assertEqual((output / "printed.png").read_bytes()[25], 6)
        with patch("subprocess.run") as run:
            render_jobs(jobs, root=self.folder)
            run.assert_not_called()
        if os.getenv("OOMP_BLENDER_PREVIEW"):
            shutil.copytree(output, Path("build/blender/example"), dirs_exist_ok=True)
