"""Calibrated photo traces geometry in millimetres."""
from helper.three_d.preview import preview as preview
from working_photo_tools import calibration, pin, sheet, sleeve, stroke


def action(**kwargs):
    traces = kwargs["traces"]
    convert, scale = calibration(**kwargs)
    builders = {
        "sheet": sheet,
        "pin": pin,
        "sleeve": sleeve,
        "stroke": stroke,
    }
    sections = []
    for trace in traces:
        builder = builders[trace["primitive"]]
        section = builder(convert=convert, scale=scale, **trace)
        section["name"] = trace["name"]
        section["material"] = trace["material"]
        sections.append(section)
    return sections
