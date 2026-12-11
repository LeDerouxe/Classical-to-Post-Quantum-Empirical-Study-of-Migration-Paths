#!/usr/bin/env python3
"""Render the Persian companion manuscript and supplement from Markdown.

These documents are author-facing Persian counterparts of the final English
JISA files. They are not submitted to JISA. The renderer never reads local
credentials or raw measurement data.
"""
from __future__ import annotations

import re
import tempfile
from contextlib import contextmanager
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submission" / "jisa" / "final"
CITATIONS = {
    "[@TLS9846]": "[1]", "[@NISTFIPS203]": "[2]", "[@NISTFIPS204]": "[3]",
    "[@NISTSP800227]": "[11]", "[@RFC7696]": "[10]", "[@RFC10024]": "[4]",
    "[@RFC9954]": "[12]", "[@Bos2015]": "[5]", "[@Sikeridis2020]": "[6]",
    "[@Paquin2020]": "[13]", "[@DoringGeitz2022]": "[7]",
    "[@Sosnowski2023]": "[8]", "[@Montenegro2026]": "[9]",
    "[@DubetskyyCano2026]": "[14]", "[@Demir2026]": "[15]",
}
IMAGE_MAP = {
    # Use the figures embedded in the author-approved English finals.  This
    # keeps the Persian companions visually and numerically aligned with the
    # submission files instead of relying on an earlier figure export.
    "figure-1-latency.svg": ("TLS_Manuscript_final_en.docx", "word/media/image1.png"),
    "figure-2-communication.svg": ("TLS_Manuscript_final_en.docx", "word/media/image2.png"),
    "figure-3-network-sensitivity.svg": ("TLS_Manuscript_final_en.docx", "word/media/image3.png"),
    "figure-s1-primary-batches.svg": ("TLS_Supplement_final_en.docx", "word/media/image1.png"),
    "figure-s2-compatibility-matrix.svg": ("TLS_Supplement_final_en.docx", "word/media/image4.png"),
}


def rtl(element) -> None:
    element = getattr(element, "_p", element)
    ppr = element.get_or_add_pPr()
    if not ppr.xpath("./w:bidi"):
        ppr.append(OxmlElement("w:bidi"))


def table_rtl(table) -> None:
    tbl_pr = table._tbl.tblPr
    bidi = OxmlElement("w:bidiVisual")
    bidi.set(qn("w:val"), "1")
    tbl_pr.append(bidi)


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    tc_pr.append(shading)


def replace_citations(text: str) -> str:
    for key, value in CITATIONS.items():
        text = text.replace(key, value)
    return text


def clean(text: str) -> str:
    text = replace_citations(text)
    text = text.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def setup(doc: Document) -> None:
    sec = doc.sections[0]
    sec.top_margin, sec.bottom_margin = Cm(2.1), Cm(2.0)
    sec.left_margin, sec.right_margin = Cm(2.1), Cm(2.1)
    normal = doc.styles["Normal"]
    normal.font.name = "Tahoma"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Tahoma")
    normal.font.size = Pt(9.5)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.05
    for style_name, size in (("Title", 15), ("Heading 1", 13), ("Heading 2", 11.5)):
        style = doc.styles[style_name]
        style.font.name = "Tahoma"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Tahoma")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0, 0, 0)
    # Word's built-in Title style may carry a theme-coloured bottom rule.
    # It is decorative and does not appear in the approved English manuscript.
    title_style = doc.styles["Title"]
    for border in title_style.element.xpath("./w:pPr/w:pBdr/w:bottom"):
        border.set(qn("w:val"), "nil")


def paragraph(doc: Document, text: str, style: str | None = None, center: bool = False) -> None:
    p = doc.add_paragraph(style=style)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.RIGHT
    rtl(p)
    run = p.add_run(clean(text))
    run.font.name = "Tahoma"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Tahoma")


def add_table(doc: Document, rows: list[list[str]]) -> None:
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_rtl(table)
    for r_idx, row in enumerate(rows):
        for c_idx, value in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if r_idx == 0:
                set_cell_shading(cell, "DDEBF7")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rtl(p)
            run = p.add_run(clean(value))
            run.font.name = "Tahoma"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "Tahoma")
            run.font.size = Pt(8)
            if r_idx == 0:
                run.bold = True


@contextmanager
def embedded_figure(svg: str):
    document_name, media_name = IMAGE_MAP[svg]
    with ZipFile(OUT / document_name) as archive, tempfile.TemporaryDirectory() as temp_dir:
        path = Path(temp_dir) / Path(media_name).name
        path.write_bytes(archive.read(media_name))
        yield path


def image(doc: Document, markdown: str) -> None:
    match = re.match(r"!\[(.*?)\]\(figures/(.*?)\)", markdown)
    if not match:
        return
    caption, svg = match.groups()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    with embedded_figure(svg) as png:
        p.add_run().add_picture(str(png), width=Cm(14.2))
    paragraph(doc, caption, center=True)


def render_markdown(source: Path, output: Path, supplement: bool) -> None:
    doc = Document()
    setup(doc)
    lines = source.read_text(encoding="utf-8").splitlines()
    title_seen = False
    i = 0
    buffer: list[str] = []

    def flush() -> None:
        nonlocal buffer
        if buffer:
            paragraph(doc, " ".join(buffer))
            buffer = []

    while i < len(lines):
        line = lines[i].strip()
        if not line:
            flush(); i += 1; continue
        if line.startswith("!["):
            flush(); image(doc, line); i += 1; continue
        if line.startswith("|"):
            flush(); rows=[]
            while i < len(lines) and lines[i].strip().startswith("|"):
                parts=[x.strip() for x in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", x) for x in parts): rows.append(parts)
                i += 1
            if rows: add_table(doc, rows)
            continue
        if line.startswith("#"):
            flush()
            level=len(line)-len(line.lstrip("#")); text=line[level:].strip()
            if text == "منابع":
                # The English final is the canonical bibliographic source.
                # Its numbered references are appended once after the Persian
                # body, so this Markdown heading does not create a duplicate.
                i += 1; continue
            if level == 1 and not title_seen:
                paragraph(doc, text, "Title", center=True); title_seen=True
                if supplement:
                    paragraph(doc, "امیررضا رضایی و پیمان نعمت‌اللهی", center=True)
                else:
                    paragraph(doc, "امیررضا رضایی، پیمان نعمت‌اللهی*", center=True)
                    paragraph(doc, "گروه مهندسی کامپیوتر، دانشکده مهندسی برق و کامپیوتر، دانشگاه حکیم سبزواری، سبزوار، ایران", center=True)
                    paragraph(doc, "* نویسنده مسئول: پیمان نعمت‌اللهی (p.neamatollahi@hsu.ac.ir)", center=True)
            else:
                paragraph(doc, text, "Heading 1" if level == 2 else "Heading 2")
            i += 1; continue
        if line.startswith("**") and line.endswith("**"):
            flush(); paragraph(doc, line[2:-2], center=True); i += 1; continue
        buffer.append(line)
        i += 1
    flush()
    if not supplement:
        paragraph(doc, "منابع", "Heading 1")
        reference_doc = Document(ROOT / "submission" / "jisa" / "final" / "TLS_Manuscript_final_en.docx")
        append = False
        for p in reference_doc.paragraphs:
            if p.text.strip() == "References":
                append = True; continue
            if append and p.text.strip():
                q = doc.add_paragraph()
                q.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run = q.add_run(p.text.strip())
                run.font.name = "Tahoma"; run.font.size = Pt(8)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)


if __name__ == "__main__":
    render_markdown(ROOT / "manuscript" / "article-fa.md", OUT / "TLS_Manuscript_final_fa.docx", False)
    render_markdown(ROOT / "manuscript" / "supplementary-fa.md", OUT / "TLS_Supplement_final_fa.docx", True)
