import unittest

import numpy as np
import yaml

from helper._framework.discovery import registry
from helper._framework.validation import read
from tool_model import build_mesh, solids


class TestBattery(unittest.TestCase):
    def setUp(self):
        self.helper = registry().require("three_d/battery_pack")
        self.params = read(self.helper.examples[0])

    def test_shell_and_datums(self):
        parts = self.helper.run(**self.params)
        self.assertEqual(parts,yaml.safe_load(yaml.safe_dump(parts)))
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents,[115,80,68],atol=0.001)
        bounds = {}
        for item,solid in zip(parts,solids(segments=parts),strict=True):
            bounds[item["name"]] = solid.bounding_box()
        self.assertAlmostEqual(bounds["Gauge rim"][3],115)
        self.assertAlmostEqual(bounds["Release paddle"][0],0)
        self.assertAlmostEqual(bounds["Release hood"][5],68)
        self.assertAlmostEqual(bounds["Shoulder"][5],49,places=5)
        self.assertAlmostEqual(bounds["Guide flange"][4]-bounds["Guide flange"][1],52)
        self.assertAlmostEqual(bounds["Grip rib 1 0"][4]-bounds["Grip rib -1 0"][1],80,places=5)
        self.assertEqual(sum(n.startswith("Indicator ") for n in bounds),3)
        self.assertEqual(sum(n.startswith("Contact shadow ") for n in bounds),5)
        self.assertEqual(sum(n.startswith("Bolt ") for n in bounds),4)
        self.assertGreater(bounds["Latch"][5],bounds["Guide flange"][5])

    def test_body_can_change_without_scaling_clip(self):
        baseline = self.helper.run(**self.params)
        self.params.update(length_mm=117,width_mm=78,capacity_ah=5,model_code="DCB184")
        variant = self.helper.run(**self.params)
        for name in ("Guide flange","Latch","Terminal finger 2"):
            self.assertEqual(next(i for i in baseline if i["name"]==name),
                             next(i for i in variant if i["name"]==name))
        np.testing.assert_allclose(build_mesh(segments=variant).extents,[117,78,68],atol=0.001)

    def test_full_badge_case_keeps_slide_dimensions(self):
        original = self.helper.run(**self.params)
        self.params.update(case_variant="full_badge", slide_shell="yellow",
                           slide_control="dark inset", capacity_decimals=0,
                           capacity_ah=5, model_code="DCB184")
        variant = self.helper.run(**self.params)
        self.assertFalse(any(p["name"].startswith("Grip pad") for p in variant))
        self.assertTrue(any(p["name"] == "Upper rim 1" for p in variant))
        old_slide = next(p for p in original if p["name"] == "Guide flange")
        new_slide = next(p for p in variant if p["name"] == "Guide flange")
        self.assertEqual({k: v for k, v in old_slide.items() if k != "material"},
                         {k: v for k, v in new_slide.items() if k != "material"})
        mesh = build_mesh(segments=variant)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [115, 80, 68], atol=0.001)

    def test_compact_case_with_unscaled_slide(self):
        self.params.update(case_variant="compact_xr", height_mm=48, shoulder_mm=29,
                           capacity_ah=2, model_code="DCB183", slide_shell="yellow",
                           slide_control="dark inset", terminal_finish="yellow",
                           gauge_housing="yellow", gauge_face="dark inset")
        parts = self.helper.run(**self.params)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [115, 80, 48], atol=0.001)
        bounds = {segment["name"]: solid.bounding_box() for segment, solid in
                  zip(parts, solids(segments=parts), strict=True)}
        self.assertAlmostEqual(bounds["Guide flange"][4] - bounds["Guide flange"][1], 52)
        self.assertEqual(sum(n.startswith("Indicator ") for n in bounds), 3)
        self.assertTrue(any(n.startswith("Print compact rating -1") for n in bounds))
        self.assertTrue(any(n.startswith("Print compact rating 1") for n in bounds))
        named_solids = dict(zip((part["name"] for part in parts),
                                solids(segments=parts), strict=True))
        for side in (-1, 1):
            guard = named_solids[f"Compact edge {side}"]
            for label in ("voltage", "XR", "maker", "rating"):
                glyph = named_solids[f"Print compact {label} {side} 0"]
                self.assertGreater((glyph - guard).volume(), 0.001)

    def test_compact_classic_without_fuel_gauge(self):
        self.params.update(case_variant="compact_xr", compact_artwork="classic",
                           case_upper_finish="grip rubber", gauge_present=False,
                           length_mm=110, height_mm=45, shoulder_mm=26,
                           capacity_ah=1.5, model_code="DCB181")
        parts = self.helper.run(**self.params)
        names = {part["name"] for part in parts}
        self.assertIn("Rear housing", names)
        self.assertNotIn("Gauge housing", names)
        self.assertFalse(any(name.startswith("Indicator ") for name in names))
        self.assertIn("Print classic rating -1 0", names)
        self.assertIn("Print classic rating 1 0", names)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [110, 80, 45], atol=0.001)

    def test_compact_legacy_distinct_label(self):
        self.params.update(case_variant="compact_xr", compact_artwork="legacy",
                           case_upper_finish="grip rubber", gauge_present=False,
                           length_mm=110, height_mm=45, shoulder_mm=26,
                           capacity_ah=1.3, model_code="DCB185")
        parts = self.helper.run(**self.params)
        names = {part["name"] for part in parts}
        self.assertIn("Print legacy voltage -1 0", names)
        self.assertIn("Print legacy maker 1 0", names)
        self.assertNotIn("Gauge housing", names)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [110, 80, 45], atol=0.001)

    def test_mid_xr_envelope_and_gauge(self):
        self.params.update(case_variant="mid_xr", length_mm=132, width_mm=84,
                           height_mm=57, shoulder_mm=38, capacity_ah=3,
                           model_code="DCB187")
        parts = self.helper.run(**self.params)
        names = {part["name"] for part in parts}
        self.assertIn("Mid side surround -1", names)
        self.assertIn("Indicator 2", names)
        self.assertNotIn("Compact edge -1", names)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [132, 84, 57], atol=0.001)

    def test_mid_powerstack_has_distinct_case_and_rating(self):
        self.params.update(case_variant="powerstack_mid", length_mm=120, width_mm=77,
                           height_mm=55, shoulder_mm=36, capacity_ah=3.5,
                           model_code="DCBP318", slide_shell="yellow")
        result = self.helper.run(**self.params)
        names = {item["name"] for item in result}
        self.assertIn("Mid pouch surround -1", names)
        self.assertIn("Print mid pouch rating -1 0", names)
        self.assertIn("Mid pouch blue bar 1 2", names)
        self.assertNotIn("Pouch band", names)
        named = dict(zip((part["name"] for part in result), solids(segments=result), strict=True))
        for side in (-1, 1):
            lettering = named[f"Print mid pouch XR {side} 0"]
            visible = lettering - named["Lower shell"] - named[f"Mid pouch surround {side}"]
            self.assertGreater(visible.volume(), 0.001)

    def test_large_powerstack_has_ribbed_end_guards(self):
        self.params.update(case_variant="powerstack_large", length_mm=132, width_mm=85,
                           height_mm=64, shoulder_mm=45, capacity_ah=5,
                           model_code="DCBP518", slide_shell="yellow")
        parts = self.helper.run(**self.params)
        names = {item["name"] for item in parts}
        self.assertIn("Large pouch end rib -1 0 0", names)
        self.assertIn("Large pouch end rib 1 1 3", names)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [132, 85, 64], atol=0.001)

    def test_flexvolt_dual_ratings_and_two_digit_capacity(self):
        self.params.update(case_variant="flexvolt", length_mm=123, width_mm=82,
                           height_mm=91, shoulder_mm=72, capacity_ah=12,
                           capacity_54v_ah=4, model_code="DCB548",
                           gauge_end="front", slide_shell="yellow")
        parts = self.helper.run(**self.params)
        names = {item["name"] for item in parts}
        self.assertIn("Print flex capacity -1 3", names)
        self.assertIn("Print flex high -1 2", names)
        self.assertIn("Base High rating 6", names)
        self.assertIn("Print flex VOLT 1 3", names)
        named = dict(zip((part["name"] for part in parts), solids(segments=parts), strict=True))
        self.assertAlmostEqual(named["Gauge rim"].bounding_box()[0], 0)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [123, 82, 91], atol=0.001)

    def test_flexvolt_larger_case_has_independent_vents(self):
        self.params.update(case_variant="flexvolt", length_mm=138, width_mm=86,
                           height_mm=98, shoulder_mm=79, capacity_ah=9,
                           capacity_54v_ah=3, flex_vent_count=8, model_code="DCB547",
                           gauge_end="front", slide_shell="yellow")
        parts = self.helper.run(**self.params)
        named = dict(zip((part["name"] for part in parts), solids(segments=parts), strict=True))
        self.assertIn("Flex lower vent -1 7", named)
        for index in range(4):
            self.assertLess((named[f"Front rib {index}"] - named["Flex rear cap"]).volume(), 0.01)
        self.assertEqual(parts, yaml.safe_load(yaml.safe_dump(parts)))
        surround = next(part for part in parts if part["name"] == "Flex surround -1")
        self.assertEqual(len(surround["holes"]), 8)
        self.assertLess(abs(named["Flex lower vent -1 0"].bounding_box()[1]), 43)
        self.assertAlmostEqual(named["Guide flange"].bounding_box()[4] -
                               named["Guide flange"].bounding_box()[1], 52)
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [138, 86, 98], atol=0.001)

    def test_powerstack_narrow_case_and_lettering(self):
        self.params.update(case_variant="powerstack", length_mm=107, width_mm=65,
                           height_mm=57, shoulder_mm=38, capacity_ah=1.7,
                           model_code="DCBP034", slide_shell="yellow",
                           slide_control="dark inset", terminal_finish="yellow",
                           gauge_housing="graphite", gauge_face="dark inset")
        parts = self.helper.run(**self.params)
        names = {part["name"] for part in parts}
        self.assertIn("Print pouch power -1 0", names)
        self.assertIn("Print pouch stack 1 4", names)
        self.assertIn("Base Code 3", names)
        code_p = next(part for part in parts if part["name"] == "Base Code 3")
        self.assertTrue(code_p.get("holes"))
        mesh = build_mesh(segments=parts)
        self.assertTrue(mesh.is_volume)
        np.testing.assert_allclose(mesh.extents, [107, 65, 57], atol=0.001)
        bounds = {part["name"]: solid.bounding_box() for part, solid in
                  zip(parts, solids(segments=parts), strict=True)}
        self.assertAlmostEqual(bounds["Guide flange"][4] - bounds["Guide flange"][1], 52)
        named = dict(zip((part["name"] for part in parts), solids(segments=parts), strict=True))
        for side in (-1, 1):
            guard = named[f"Pouch end guard {side} 1"]
            for index in range(3):
                bar = named[f"Pouch blue bar {side} {index}"]
                self.assertGreater((bar - guard).volume(), 0.001)

    def test_invalid_stations(self):
        self.params["contact_offsets_mm"] = [0,0,0,0,0]
        with self.assertRaisesRegex(ValueError,"slot"):
            self.helper.run(**self.params)
