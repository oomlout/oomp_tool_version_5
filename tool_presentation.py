"""Use the OOBB presentation manual for contact sheets and review pages."""
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

import pymupdf
import resvg_py
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

from tool_catalogue import ROOT


def load_layout(**kwargs):
    base = Path(kwargs.get("base", ROOT.parent / "oomlout_oobb_version_5"))
    path = base / "presentation/scripts/manual_layout.py"
    if not path.is_file():
        path = ROOT / "source_file/oobb_presentation/manual_layout.py"
    spec = spec_from_file_location("oobb_manual_layout", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


layout = load_layout()


def manual(**kwargs):
    title = kwargs["title"]
    buffer = kwargs["buffer"]
    # Retain the base layout's fonts, page size, captions and footer.
    # Replace the file destination with an invariant in-memory PDF.
    book = layout.Manual("", title)
    book.canvas = Canvas(buffer, pagesize=(book.width, book.height), invariant=1, pageCompression=1)
    book.canvas.setTitle(title)
    book.canvas.setAuthor("AI-generated project documentation")
    return book


def picture(book, path, x, y, width, height, pixels=1050):
    if path.suffix == ".svg":
        png = resvg_py.svg_to_bytes(
            svg_string=path.read_text(encoding="utf-8"),
            width=pixels,
            dpi=96,
            background=layout.PAPER,
        )
        source = ImageReader(BytesIO(png))
    else:
        source = str(path)
    book.canvas.drawImage(source, x, book.height-y-height, width, height,
                          preserveAspectRatio=True, anchor="c", mask="auto")


def page_image(**kwargs):
    pdf = kwargs["pdf"]
    index = kwargs.get("index", 0)
    width = kwargs.get("width", 1800)
    page = pdf[index]
    scale = width / page.rect.width
    return page.get_pixmap(matrix=pymupdf.Matrix(scale, scale)).tobytes("png")


def caption(book, x, y, title, width, body=""):
    return book.caption(x, y, escape(title), escape(body), width)
