"""Render a module-content JSON file into a Draft Modul style .docx.

Usage: python scripts/build_module.py <content.json> <output.docx>
"""
import json
import sys

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ACCENT = RGBColor(0x28, 0x77, 0x44)
FONT = "Calibri"


def set_cell_shading(cell, hex_fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    cell._tc.get_or_add_tcPr().append(shd)


def add_page_number(paragraph):
    run = paragraph.add_run()
    for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if kind:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def setup_document(meta):
    doc = Document()
    section = doc.sections[0]
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    for side in ("left_margin", "right_margin"):
        setattr(section, side, Cm(2.5))
    section.top_margin = section.bottom_margin = Cm(2.2)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    for name, size in (("Heading 1", 15), ("Heading 2", 13), ("Heading 3", 11.5)):
        style = doc.styles[name]
        style.font.name = FONT
        style.font.size = Pt(size)
        style.font.color.rgb = ACCENT
        style.font.bold = True

    header = section.header.paragraphs[0]
    header.text = meta.get("header", meta["title"])
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header.runs[0].font.size = Pt(9)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_page_number(footer)
    return doc


def add_table(doc, header, rows, first_col_bold=False):
    cols = len(header) if header else len(rows[0])
    table = doc.add_table(rows=0, cols=cols)
    table.style = "Table Grid"
    if header:
        cells = table.add_row().cells
        for cell, text in zip(cells, header):
            cell.text = str(text)
            cell.paragraphs[0].runs[0].font.bold = True
            set_cell_shading(cell, "E2F0E6")
    for row in rows:
        cells = table.add_row().cells
        for i, (cell, text) in enumerate(zip(cells, row)):
            lines = str(text).split("\n")
            cell.text = lines[0]
            for line in lines[1:]:
                cell.add_paragraph(line)
            if first_col_bold and i == 0:
                for run in cell.paragraphs[0].runs:
                    run.font.bold = True
    doc.add_paragraph()


def render_block(doc, block):
    kind = block["type"]
    if kind == "p":
        doc.add_paragraph(block["text"])
    elif kind == "h":
        doc.add_heading(block["text"], level=block.get("level", 2))
    elif kind in ("bullets", "numbered"):
        style = "List Bullet" if kind == "bullets" else "List Number"
        for item in block["items"]:
            doc.add_paragraph(item, style=style)
    elif kind == "table":
        add_table(doc, block.get("header"), block["rows"])
    elif kind == "kv":
        add_table(doc, None, block["rows"], first_col_bold=True)
    elif kind == "issue_table":
        rows = [[i["no"], i["issue"], i["severity"], i["fix"]] for i in block["issues"]]
        add_table(doc, ["#", "Isu", "Tingkat", "Dampak / perbaikan"], rows)
    elif kind == "calc":
        doc.add_paragraph(
            f"Perhitungan: {block['label']} = {block['expr']} = {block['correct']} "
            f"{block.get('unit', '')} (tertulis di laporan: {block['stated']})"
        )
    elif kind == "page_break":
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    else:
        raise ValueError(f"Unknown block type: {kind}")


def render_title_page(doc, meta):
    for _ in range(4):
        doc.add_paragraph()
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run(meta["title"])
    run.font.size, run.font.bold, run.font.color.rgb = Pt(22), True, ACCENT
    for line in meta.get("subtitle_lines", []):
        p = doc.add_paragraph(line)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    if meta.get("versions"):
        doc.add_heading("Rekam Jejak Dokumen", level=3)
        add_table(doc, ["Versi", "Tanggal", "Deskripsi", "Disiapkan", "Diperiksa"], meta["versions"])
    render_block(doc, {"type": "page_break"})


def build(content, out_path):
    doc = setup_document(content["meta"])
    render_title_page(doc, content["meta"])
    for part in content["chapters"] + content.get("appendices", []):
        doc.add_heading(part["title"], level=1)
        for block in part["blocks"]:
            render_block(doc, block)
        if part.get("page_break_after"):
            render_block(doc, {"type": "page_break"})
    doc.save(out_path)


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python scripts/build_module.py <content.json> <output.docx>")
    with open(sys.argv[1], encoding="utf-8") as fh:
        content = json.load(fh)
    build(content, sys.argv[2])
    print(f"Wrote {sys.argv[2]}")


if __name__ == "__main__":
    main()
