"""Compatibility entry point for publishing the registered photo measurements."""
from pathlib import Path

from PIL import Image

from helper._framework.discovery import registry
from helper._framework.validation import local
from tool_catalogue import write_file


def photo_drawings(**kwargs):
    folder = Path(kwargs["folder"])
    part = kwargs["part"]
    helper, _ = registry().select("photo", part)
    with Image.open(local(folder, part["parameters"]["photo"])) as image:
        return helper.run(part=part, image_size=list(image.size))


def publish(**kwargs):
    folder = Path(kwargs["folder"])
    for name, text in photo_drawings(**kwargs).items():
        write_file(local(folder, name), text)
