"""Stamp 'DRAFT CALEB ADAMS' diagonally across every page of a PDF, in place.

Used for the writing essay PDF (not the lathe or flexure files). Run it once on a PDF
before committing it (running it twice stamps twice):

    pip install pypdf reportlab
    python tools/watermark_pdf.py artifacts/writing/new_paper.pdf
"""
import io
import math
import sys

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas

TEXT = "DRAFT CALEB ADAMS"


def stamp(width, height):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=(width, height))
    diagonal = math.hypot(width, height)
    size = 0.8 * diagonal / (0.6 * len(TEXT))   # rough width of Helvetica-Bold
    c.setFont("Helvetica-Bold", size)
    c.setFillColorRGB(0.6, 0.6, 0.6)
    c.setFillAlpha(0.25)
    c.translate(width / 2, height / 2)
    c.rotate(math.degrees(math.atan2(height, width)))
    c.drawCentredString(0, -size / 3, TEXT)
    c.save()
    buffer.seek(0)
    return PdfReader(buffer).pages[0]


for path in sys.argv[1:]:
    writer = PdfWriter(clone_from=path)
    for page in writer.pages:
        box = page.mediabox
        page.merge_transformed_page(stamp(float(box.width), float(box.height)),
                                    [1, 0, 0, 1, float(box.left), float(box.bottom)])
    writer.compress_identical_objects()
    with open(path, "wb") as f:
        writer.write(f)
    print(path, len(writer.pages), "pages stamped")
