#!/usr/bin/env python3
"""Render the audited JISA Markdown manuscript as a reviewer-friendly A4 DOCX."""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "submission" / "jisa" / "jisa-submission-manuscript-en.md"
OUTPUT = ROOT / "submission" / "jisa" / "jisa-submission-manuscript-en.docx"
FIGURES = ROOT / "submission" / "jisa" / "figures-png"
MAIN_FIGURES = {"figure-1-latency", "figure-2-communication", "figure-3-network-sensitivity"}


def font(run, size: float = 11, *, bold: bool = False, italic: bool = False) -> None:
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold, run.italic = bold, italic


def add_inline(paragraph, text: str, size: float = 11) -> None:
    token = re.compile(r"(\*\*.*?\*\*|`.*?`|\*.*?\*|\^[A-Za-z,*]+)")
    position = 0
    for match in token.finditer(text):
        if match.start() > position:
            font(paragraph.add_run(text[position:match.start()]), size)
        item = match.group(0)
        if item.startswith("^"):
            run = paragraph.add_run(item[1:])
            font(run, size)
            run.font.superscript = True
        elif item.startswith("**"):
            font(paragraph.add_run(item[2:-2]), size, bold=True)
        elif item.startswith("`"):
            font(paragraph.add_run(item[1:-1]), size)
        else:
            font(paragraph.add_run(item[1:-1]), size, italic=True)
        position = match.end()
    if position < len(text):
        font(paragraph.add_run(text[position:]), size)


def set_repeat_header(row) -> None:
    marker = OxmlElement("w:tblHeader")
    marker.set(qn("w:val"), "true")
    row._tr.get_or_add_trPr().append(marker)


def prevent_row_split(row) -> None:
    row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))


def table_border(table, edge: str, val: str, size: str = "6") -> None:
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    node = borders.find(qn(f"w:{edge}"))
    if node is None:
        node = OxmlElement(f"w:{edge}")
        borders.append(node)
    node.set(qn("w:val"), val)
    node.set(qn("w:sz"), size)
    node.set(qn("w:color"), "000000")


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    raw, index = [], start
    while index < len(lines) and lines[index].strip().startswith("|"):
        raw.append(lines[index].strip())
        index += 1
    rows: list[list[str]] = []
    for line in raw:
        values = [item.strip() for item in line.strip("|").split("|")]
        if not all(re.fullmatch(r":?-{3,}:?", item) for item in values):
            rows.append(values)
    return rows, index


def add_table(doc: Document, rows: list[list[str]]) -> None:
    table = doc.add_table(rows=0, cols=len(rows[0]))
    table.autofit = True
    for edge in ("left", "right", "insideV"):
        table_border(table, edge, "nil", "0")
    table_border(table, "top", "single", "8")
    table_border(table, "insideH", "single", "4")
    table_border(table, "bottom", "single", "8")
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        prevent_row_split(table.rows[-1])
        for value, cell in zip(values, cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (row_index == 0 or len(value) < 18) else WD_ALIGN_PARAGRAPH.LEFT
            add_inline(p, value, 8.5)
            for run in p.runs:
                run.bold = row_index == 0
        if row_index == 0:
            set_repeat_header(table.rows[0])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_figure(doc: Document, line: str) -> None:
    match = re.fullmatch(r"!\[(.*?)\]\(figures/(.*?)\.svg\)", line.strip())
    if not match:
        raise ValueError(f"unexpected figure markup: {line}")
    caption, stem = match.groups()
    if stem not in MAIN_FIGURES:
        raise ValueError(f"supplementary/non-main figure embedded in main manuscript: {stem}")
    image = FIGURES / f"{stem}.png"
    if not image.exists():
        raise FileNotFoundError(image)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(str(image), width=Mm(158))
    caption_p = doc.add_paragraph()
    caption_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption_p.paragraph_format.space_after = Pt(8)
    add_inline(caption_p, caption, 9.5)
    for run in caption_p.runs:
        run.italic = True


def page_field(paragraph) -> None:
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    paragraph._p.append(field)


def configure_styles(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = "Times New Roman", Pt(11)
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.space_after = Pt(5)
    for level, size in ((1, 13), (2, 11.5), (3, 11)):
        style = doc.styles[f"Heading {level}"]
        style.font.name, style.font.size, style.font.bold = "Times New Roman", Pt(size), True
        style._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(11 if level == 1 else 8)
        style.paragraph_format.space_after = Pt(4)
        style.paragraph_format.keep_with_next = True
    doc.styles.add_style("Manuscript Caption", WD_STYLE_TYPE.PARAGRAPH)


def main() -> None:
    lines = INPUT.read_text(encoding="utf-8").splitlines()
    doc = Document()
    doc.core_properties.title = "From Classical to Post-Quantum: An Empirical Study of TLS Migration Paths, Performance Overhead, and Compatibility"
    doc.core_properties.author = "Amirreza Rezaee; Peyman Neamatollahi"
    section = doc.sections[0]
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.top_margin, section.bottom_margin = Mm(21), Mm(20)
    section.left_margin, section.right_margin = Mm(21), Mm(21)
    configure_styles(doc)
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if not line:
            index += 1
        elif line.startswith("# "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(11)
            add_inline(p, line[2:], 15)
            for run in p.runs:
                run.bold = True
            index += 1
        elif line.startswith("### "):
            p = doc.add_paragraph(style="Heading 3")
            add_inline(p, line[4:], 11)
            index += 1
        elif line.startswith("## "):
            p = doc.add_paragraph(style="Heading 1")
            add_inline(p, line[3:], 13)
            index += 1
        elif line.startswith("|"):
            rows, index = parse_table(lines, index)
            add_table(doc, rows)
        elif line.startswith("!["):
            add_figure(doc, line)
            index += 1
        elif line.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, line[2:], 11)
            index += 1
        else:
            paragraph_lines = [line]
            index += 1
            while index < len(lines):
                candidate = lines[index].strip()
                if not candidate or candidate.startswith(("#", "|", "![", "- ")):
                    break
                paragraph_lines.append(candidate)
                index += 1
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(5)
            add_inline(p, " ".join(paragraph_lines), 11)
    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_inline(header, "TLS migration paths, performance overhead, and compatibility", 8.5)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_inline(footer, "Page ", 8.5)
    page_field(footer)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
