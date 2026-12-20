"""Caliper geometry in millimetres."""
from helper.three_d.preview import preview as preview
from helper.three_d.primitives import outline


def action(**kwargs):
    length = kwargs.get("overall_length_mm", 233)
    width = kwargs.get("beam_width_mm", 16)
    jaw = kwargs.get("outside_jaw_mm", 40)
    half = width / 2
    sections = []
    sections.append(outline([[-half, 0], [half, 0], [half, length], [-half, length]], depth_mm=3))
    sections.append(outline([[-half-jaw, 0], [half, 0], [half+16.5, 13], [half, 8],
                 [-half, 8], [-half-jaw, 3]], depth_mm=3))
    sections.append(outline([[-half-jaw, 3], [-half, 6], [half, 6], [half+16.5, 13],
                 [half, 16], [-half, 16], [-half-jaw+6, 8]], depth_mm=3))
    sections.append(outline([[-16, 12], [16, 12], [16, 65], [-16, 65]], depth_mm=13))
    sections.append(outline([[-10, 19], [10, 19], [10, 53], [-10, 53]], bottom_mm=13, depth_mm=1))
    return sections
