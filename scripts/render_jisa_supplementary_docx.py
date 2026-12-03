#!/usr/bin/env python3
"""Render the English supplementary material as a separate A4 Word file."""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "manuscript" / "supplementary-en.md"
OUTPUT = ROOT / "submission" / "jisa" / "jisa-supplementary-material-en.docx"
FIGURES = ROOT / "submission" / "jisa" / "figures-png"
SUPPLEMENTARY_FIGURES = {"figure-s1-primary-batches", "figure-s2-compatibility-matrix"}
SHORT_TITLE = "Supplementary material: TLS migration paths"


def set_font(run, size: float = 11, *, bold: bool = False, italic: bool = False) -> None:
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold, run.italic = bold, italic


def add_inline(paragraph, text: str, size: float = 11) -> None:
    token = re.compile(r"(\*\*.*?\*\*|`.*?`|\*.*?\*)")
    start = 0
    for match in token.finditer(text):
        if match.start() > start:
            set_font(paragraph.add_run(text[start:match.start()]), size)
        item = match.group(0)
        if item.startswith("**"):
            set_font(paragraph.add_run(item[2:-2]), size, bold=True)
        elif item.startswith("`"):
            set_font(paragraph.add_run(item[1:-1]), size)
        else:
            set_font(paragraph.add_run(item[1:-1]), size, italic=True)
        start = match.end()
    if start < len(text):
        set_font(paragraph.add_run(text[start:]), size)


def add_element(parent, tag: str, **attributes):
    item = OxmlElement(tag)
    for name, value in attributes.items():
        item.set(qn(f"w:{name}"), str(value))
    parent.append(item)
    return item


def set_table_borders(table) -> None:
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge, value, size in (
        ("left", "nil", "0"), ("right", "nil", "0"), ("insideV", "nil", "0"),
        ("top", "single", "8"), ("insideH", "single", "4"), ("bottom", "single", "8"),
    ):
        node = borders.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            borders.append(node)
        node.set(qn("w:val"), value)
        node.set(qn("w:sz"), size)
        node.set(qn("w:color"), "000000")


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    raw, index = [], start
    while index < len(lines) and lines[index].strip().startswith("|"):
        raw.append(lines[index].strip())
        index += 1
    rows = []
    for line in raw:
        values = [value.strip() for value in line.strip("|").split("|")]
        if not all(re.fullmatch(r":?-{3,}:?", value) for value in values):
            rows.append(values)
    return rows, index


def add_table(doc: Document, rows: list[list[str]]) -> None:
    table = doc.add_table(rows=0, cols=len(rows[0]))
    table.autofit = True
    set_table_borders(table)
    for row_index, values in enumerate(rows):
        cells = table.add_row().cells
        add_element(table.rows[-1]._tr.get_or_add_trPr(), "w:cantSplit")
        for value, cell in zip(values, cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if row_index == 0 or len(value) < 19 else WD_ALIGN_PARAGRAPH.LEFT
            add_inline(p, value, 8.3)
            for run in p.runs:
                run.bold = row_index == 0
        if row_index == 0:
            marker = add_element(table.rows[0]._tr.get_or_add_trPr(), "w:tblHeader", val="true")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_figure(doc: Document, line: str) -> None:
    match = re.fullmatch(r"!\[(.*?)\]\(figures/(.*?)\.svg\)", line.strip())
    if not match:
        raise ValueError(f"Unexpected figure markup: {line}")
    caption, stem = match.groups()
    if stem not in SUPPLEMENTARY_FIGURES:
        raise ValueError(f"Non-supplementary figure in supplement: {stem}")
    image = FIGURES / f"{stem}.png"
    if not image.exists():
        raise FileNotFoundError(image)
    image_p = doc.add_paragraph()
    image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    image_p.paragraph_format.space_before = Pt(5)
    image_p.paragraph_format.space_after = Pt(2)
    image_p.add_run().add_picture(str(image), width=Mm(158))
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
    normal.font.name, normal.font.size, normal.font.color.rgb = "Times New Roman", Pt(11), RGBColor(0, 0, 0)
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    normal.paragraph_format.line_spacing = 1.12
    normal.paragraph_format.space_after = Pt(5)
    for level, size in ((1, 13), (2, 11.5)):
        style = doc.styles[f"Heading {level}"]
        style.font.name, style.font.size, style.font.bold = "Times New Roman", Pt(size), True
        style.font.color.rgb = RGBColor(0, 0, 0)
        style._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
        style.paragraph_format.space_before = Pt(11 if level == 1 else 8)
        style.paragraph_format.space_after = Pt(4)
        style.paragraph_format.keep_with_next = True


def main() -> None:
    lines = INPUT.read_text(encoding="utf-8").splitlines()
    doc = Document()
    doc.core_properties.title = "Supplementary Material: TLS Migration Paths"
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
            p.paragraph_format.space_after = Pt(5)
            add_inline(p, line[2:], 15)
            for run in p.runs:
                run.bold = True
            subtitle = doc.add_paragraph()
            subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
            subtitle.paragraph_format.space_after = Pt(11)
            add_inline(subtitle, "From Classical to Post-Quantum: An Empirical Study of TLS Migration Paths, Performance Overhead, and Compatibility", 10)
            for run in subtitle.runs:
                run.italic = True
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
    add_inline(header, SHORT_TITLE, 8.5)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_inline(footer, "Page ", 8.5)
    page_field(footer)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
