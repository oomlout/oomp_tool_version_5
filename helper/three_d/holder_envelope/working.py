"""Holder envelope geometry in millimetres."""
from copy import deepcopy
from helper.three_d.preview import preview as preview


def action(**kwargs):
    profile = kwargs["profile"]
    if not profile:
        raise ValueError("A holder envelope needs a clearance profile")
    return deepcopy(profile)
