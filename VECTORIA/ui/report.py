"""PDF report: calculation text plus the graph, built with ReportLab and Matplotlib."""
from __future__ import annotations

import io
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

from core import explain
from core import vector_math as vm
from core.formatting import fmt, tup
from ui import plots

_FONTS_READY = False


def _register_fonts() -> None:
    global _FONTS_READY
    if _FONTS_READY:
        return
    import matplotlib
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    ttf = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
    pdfmetrics.registerFont(TTFont("DejaVu", str(ttf / "DejaVuSans.ttf")))
    pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(ttf / "DejaVuSans-Bold.ttf")))
    pdfmetrics.registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold", italic="DejaVu", boldItalic="DejaVu-Bold")
    _FONTS_READY = True


def pdf_filename(op: str) -> str:
    return op.replace(" ", "_") + "_Calculation_and_Graph.pdf"


def build_pdf(op: str, a, b=None, k=None) -> bytes:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import HRFlowable, Image, KeepTogether, Paragraph, SimpleDocTemplate, Spacer

    _register_fonts()
    a = vm.as_vector(a)
    expl = explain.explain(op, a, b, k)
    det = explain.detail_text(op, a, b, k)
    scene, title = plots.make_scene(op, a, b, k)
    png = plots.render_png(scene, title)

    navy, muted, purple = colors.HexColor("#142B4A"), colors.HexColor("#778196"), colors.HexColor("#8B7CF6")
    h1 = ParagraphStyle("h1", fontName="DejaVu-Bold", fontSize=18, leading=23, textColor=navy, spaceAfter=2)
    sub = ParagraphStyle("sub", fontName="DejaVu", fontSize=8.5, leading=12, textColor=muted, spaceAfter=8)
    h2 = ParagraphStyle("h2", fontName="DejaVu-Bold", fontSize=11.5, leading=15, textColor=navy, spaceBefore=12, spaceAfter=4)
    body = ParagraphStyle("body", fontName="DejaVu", fontSize=9.5, leading=14.5, textColor=colors.HexColor("#202938"))
    mono = ParagraphStyle("mono", parent=body, fontName="DejaVu-Bold", fontSize=10.5, leading=15)
    step = ParagraphStyle("step", parent=body, leftIndent=16, firstLineIndent=-16, spaceAfter=3)

    def P(text, style=body):
        return Paragraph(escape(text).replace("\n", "<br/>"), style)

    inputs = [f"Vector A = {tup(a)}"]
    if b is not None and op in (vm.ADD, vm.SUB, vm.DOT, vm.CROSS, vm.ANGLE, vm.PROJ):
        inputs.append(f"Vector B = {tup(vm.as_vector(b))}")
    if op == vm.SCALAR:
        inputs.append(f"Scalar k = {fmt(k)}")

    story = [P(f"{op}: Calculation and Graph", h1),
             P(f"VECTORIA · An Interactive Linear Algebra Laboratory · {datetime.now().strftime('%d %B %Y, %H:%M')}", sub),
             HRFlowable(width="100%", thickness=1.2, color=purple, spaceAfter=4),
             P("Input", h2), P("\n".join(inputs)),
             P("Formula", h2), P(det["plain_formula"], mono),
             P("Step-by-step calculation", h2)]
    for i, line in enumerate(det["detail"], 1):
        story.append(P(f"{i}.  {line}", step))
    story += [P("Result", h2), P("\n".join(det["result_plain"]), mono),
              P("Interpretation", h2), P(expl["interpretation"])]
    for note in expl["notes"]:
        story.append(P("Note: " + note))
    width = 14.5 * cm
    story.append(KeepTogether([P("Graph", h2), Image(io.BytesIO(png), width=width, height=width * 1.0, kind="proportional"), Spacer(1, 4)]))

    buf = io.BytesIO()
    SimpleDocTemplate(buf, pagesize=A4, leftMargin=2.2 * cm, rightMargin=2.2 * cm, topMargin=2 * cm, bottomMargin=1.8 * cm,
                      title=f"{op}: Calculation and Graph", author="VECTORIA").build(story)
    return buf.getvalue()
