"""Gera o currículo em PDF (A4, 1 página) a partir de um JSON (ver templates/curriculo.exemplo.json).
Uso: python3 scripts/gerar_cv.py <curriculo.json> <saida.pdf>"""
import json, sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, KeepTogether
from reportlab.platypus.flowables import HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Helvetica padrão do PDF (mesmas medidas da Liberation Sans) -> arquivo de ~5 KB
pdfmetrics.registerFontFamily("Helvetica", normal="Helvetica", bold="Helvetica-Bold", italic="Helvetica-Oblique", boldItalic="Helvetica-BoldOblique")

INK = colors.HexColor("#1a1a1a"); MUTED = colors.HexColor("#555555"); ACCENT = colors.HexColor("#1f3a5f")
MARGIN = 15 * mm


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def rich(s):
    return "".join(("<b>%s</b>" if i % 2 else "%s") % p for i, p in enumerate(esc(s).split("**")))


def build(data, path, size):
    lead = size * 1.32
    st = {
        "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=size + 9, leading=size + 12, textColor=ACCENT),
        "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=size - 1.25, leading=lead, textColor=MUTED),
        "sec": ParagraphStyle("sec", fontName="Helvetica-Bold", fontSize=size + 0.5, leading=size + 3, textColor=ACCENT),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=size, leading=lead, textColor=INK, alignment=TA_LEFT),
        "head": ParagraphStyle("head", fontName="Helvetica", fontSize=size, leading=lead, textColor=INK),
        "date": ParagraphStyle("date", fontName="Helvetica", fontSize=size - 0.5, leading=lead, textColor=MUTED, alignment=TA_RIGHT),
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=size, leading=lead, textColor=INK,
                                 leftIndent=10, bulletIndent=2, bulletFontName="Helvetica"),
    }
    W = A4[0] - 2 * MARGIN - 12
    gap_sec, gap_entry = size * 0.95, size * 0.45

    def row(left, right):
        t = Table([[Paragraph(rich(left), st["head"]), Paragraph(esc(right or ""), st["date"])]],
                  colWidths=[W * 0.78, W * 0.22], hAlign="LEFT")
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")] +
                              [(k, (0, 0), (-1, -1), 0) for k in ("LEFTPADDING", "RIGHTPADDING", "TOPPADDING", "BOTTOMPADDING")]))
        return t

    flow = [Paragraph(esc(data["name"]), st["name"]), Spacer(1, 2), Paragraph(esc(data["contact"]), st["contact"])]
    for sec in data["sections"]:
        block = [Spacer(1, gap_sec), Paragraph(esc(sec["title"].upper()), st["sec"]),
                 HRFlowable(width="100%", thickness=0.6, color=ACCENT, spaceBefore=1.5, spaceAfter=size * 0.4)]
        first = True
        for it in sec["items"]:
            if not first:
                block.append(Spacer(1, gap_entry))
            first = False
            if "text" in it:
                block.append(Paragraph(rich(it["text"]), st["body"]))
            elif "skill" in it:
                block.append(Paragraph("<b>%s:</b> %s" % (esc(it["skill"]), esc(it["value"])), st["body"]))
                first = True
            else:
                block.append(row(it["head"], it.get("date")))
                for b in it.get("bullets", []):
                    block.append(Paragraph(rich(b), st["bullet"], bulletText="•"))
        flow.append(KeepTogether(block))
    pages = []
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN, topMargin=13 * mm,
                            bottomMargin=12 * mm, title=data["name"] + " — Currículo", author=data["name"])
    doc.build(flow, onLaterPages=lambda c, d: pages.append(1))
    return len(pages) + 1


def main(src, out):
    data = json.load(open(src, encoding="utf-8"))
    size = 10.5
    while size >= 8.25:
        if build(data, out, size) == 1:
            print(f"{out}: 1 página, fonte {size}")
            return
        size -= 0.25
    raise SystemExit(f"{out}: não coube em 1 página")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
