"""
UniAssist Pro — Document Builder
Reusable functions for creating clean, minimal DOCX files with the 2-color design system.

Usage:
    from doc_builder import AssignmentDoc
    doc = AssignmentDoc("CS601", "Data Communication", "Spring 2026", "Assignment", "01", "15")
    doc.add_question_header("Question No. 1")
    doc.add_scenario("Life-Care Hospital has two wards...")
    doc.add_sub_question("(i)", "Identify the network topology...")
    doc.add_answer_label()
    doc.add_body_text("Network Topology: Mesh Topology")
    doc.add_formula("Number of cables = n(n - 1) / 2")
    doc.add_final_answer("Number of cables required = 105 cables")
    doc.save("output.docx")
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# === DESIGN SYSTEM CONSTANTS ===
BLUE = RGBColor(0x1F, 0x38, 0x64)
BLACK = RGBColor(0x00, 0x00, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BLUE_HEX = "D6E4F0"
BLUE_HEX = "1F3864"
BORDER_COLOR = "8DB4E2"
FOOTER_GRAY = RGBColor(0x66, 0x66, 0x66)

BODY_FONT = "Arial"
CODE_FONT = "Courier New"
BODY_SIZE = Pt(11)
HEADING_SIZE = Pt(13)
TITLE_SIZE = Pt(16)
SMALL_SIZE = Pt(10)
FOOTER_SIZE = Pt(9)


def _set_shading(element, color_hex):
    """Apply shading to a paragraph or cell."""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{color_hex}"/>')
    if hasattr(element, '_p'):
        element._p.get_or_add_pPr().append(shading)
    elif hasattr(element, '_tc'):
        element._tc.get_or_add_tcPr().append(shading)


def _set_cell_borders(cell, color=BORDER_COLOR, sz="4"):
    """Apply thin borders to a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn('w:tcBorders'))
    if old is not None:
        tcPr.remove(old)
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)


def _set_cell_margins(cell, top=40, bottom=40, left=80, right=80):
    """Set internal margins (padding) for a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    margins = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(margins)


def _add_run(para, text, bold=False, color=BLACK, size=BODY_SIZE, font=BODY_FONT):
    """Add a formatted run to a paragraph."""
    run = para.add_run(text)
    run.bold = bold
    run.font.color.rgb = color
    run.font.size = size
    run.font.name = font
    return run


def _fill_cell(cell, text, bold=False, color=BLACK, size=BODY_SIZE, align=WD_ALIGN_PARAGRAPH.CENTER, fill_hex=None):
    """Fill a table cell with formatted text."""
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    _add_run(p, text, bold=bold, color=color, size=size)
    if fill_hex:
        _set_shading(cell, fill_hex)
    _set_cell_borders(cell)
    _set_cell_margins(cell)


class AssignmentDoc:
    """Builder for clean, minimal assignment documents."""

    def __init__(self, course_code, course_title, semester, assessment_type, assessment_no, total_marks, university="Virtual University of Pakistan", department="Department of Computer Science"):
        self.doc = Document()
        self.course_code = course_code
        self.course_title = course_title
        self.semester = semester
        self.assessment_type = assessment_type
        self.assessment_no = assessment_no
        self.total_marks = total_marks

        # Set default font
        style = self.doc.styles['Normal']
        style.font.name = BODY_FONT
        style.font.size = BODY_SIZE
        style.font.color.rgb = BLACK

        # Page setup
        section = self.doc.sections[0]
        section.page_width = Emu(7560310)
        section.page_height = Emu(10692130)
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1.2)
        section.right_margin = Inches(1.2)

        # Title
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _add_run(p, university, bold=True, color=BLUE, size=TITLE_SIZE)

        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        border = parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            f'<w:bottom w:val="single" w:sz="6" w:space="4" w:color="{BLUE_HEX}"/>'
            f'</w:pBdr>'
        )
        p._p.get_or_add_pPr().append(border)
        _add_run(p, department, color=BLACK, size=BODY_SIZE)

        self.doc.add_paragraph()

        # Course info table
        info_table = self.doc.add_table(rows=2, cols=4)
        info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        headers = ["Course Code", "Semester", f"{assessment_type} No.", "Total Marks"]
        values = [course_code, semester, assessment_no, total_marks]
        for i, h in enumerate(headers):
            _fill_cell(info_table.cell(0, i), h, bold=True, color=WHITE, size=SMALL_SIZE, fill_hex=BLUE_HEX)
        for i, v in enumerate(values):
            _fill_cell(info_table.cell(1, i), v, bold=True, color=BLUE)

        self.doc.add_paragraph()

        # Student info table
        student_table = self.doc.add_table(rows=2, cols=4)
        student_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        s_headers = ["Student Name", "Student ID", "Due Date", "Course Title"]
        s_values = ["_________________", "_________________", "", course_title]
        for i, h in enumerate(s_headers):
            _fill_cell(student_table.cell(0, i), h, bold=True, color=WHITE, size=SMALL_SIZE, fill_hex=BLUE_HEX)
        for i, v in enumerate(s_values):
            _fill_cell(student_table.cell(1, i), v, color=BLUE)

        self.doc.add_paragraph()
        self.doc.add_paragraph()

        # Footer
        footer = section.footer
        footer.is_linked_to_previous = False
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer_text = f"{course_code} - {course_title}  |  {assessment_type} No. {assessment_no}  |  {semester}  |  {university}"
        run = fp.add_run(footer_text)
        run.font.size = FOOTER_SIZE
        run.font.color.rgb = FOOTER_GRAY
        run.font.name = BODY_FONT

    def add_question_header(self, text):
        """Add a dark blue question header bar (e.g., 'Question No. 1')."""
        p = self.doc.add_paragraph()
        _set_shading(p, BLUE_HEX)
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        _add_run(p, f"  {text}", bold=True, color=WHITE, size=HEADING_SIZE)

    def add_scenario(self, text):
        """Add a light blue scenario/context box."""
        p = self.doc.add_paragraph()
        _set_shading(p, LIGHT_BLUE_HEX)
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        _add_run(p, text, color=BLUE, size=BODY_SIZE)
        self.doc.add_paragraph()

    def add_sub_question(self, label, text):
        """Add a sub-question (e.g., '(i) Calculate the...')."""
        p = self.doc.add_paragraph()
        _add_run(p, f"{label}  {text}", bold=True, size=BODY_SIZE)

    def add_answer_label(self):
        """Add the 'Answer:' label in blue."""
        p = self.doc.add_paragraph()
        _add_run(p, "Answer:", bold=True, color=BLUE, size=BODY_SIZE)

    def add_body_text(self, text, bold=False):
        """Add regular body text."""
        p = self.doc.add_paragraph()
        _add_run(p, text, bold=bold, size=BODY_SIZE)

    def add_labeled_text(self, label, text):
        """Add text with a bold label (e.g., 'Network Topology: Mesh Topology')."""
        p = self.doc.add_paragraph()
        _add_run(p, f"{label}: ", bold=True, size=BODY_SIZE)
        _add_run(p, text, size=BODY_SIZE)

    def add_formula(self, text):
        """Add a formula line in Courier New."""
        p = self.doc.add_paragraph()
        _add_run(p, text, size=BODY_SIZE, font=CODE_FONT)

    def add_labeled_formula(self, label, formula):
        """Add a formula with a bold label (e.g., 'Formula: n(n-1)/2')."""
        p = self.doc.add_paragraph()
        _add_run(p, f"{label}  ", bold=True, size=BODY_SIZE)
        _add_run(p, formula, size=BODY_SIZE, font=CODE_FONT)

    def add_final_answer(self, text):
        """Add a final answer line in bold blue."""
        p = self.doc.add_paragraph()
        _add_run(p, text, bold=True, color=BLUE, size=BODY_SIZE)

    def add_spacer(self):
        """Add an empty paragraph as a spacer."""
        self.doc.add_paragraph()

    def add_page_break(self):
        """Add a page break."""
        self.doc.add_page_break()

    def add_table(self, headers, rows, col_widths=None):
        """
        Add a formatted table with dark blue headers and alternating light blue rows.

        Args:
            headers: list of header strings
            rows: list of lists of cell strings
            col_widths: optional list of column widths (not enforced but stored)
        """
        table = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER

        # Header row
        for i, h in enumerate(headers):
            _fill_cell(table.cell(0, i), h, bold=True, color=WHITE, size=SMALL_SIZE, fill_hex=BLUE_HEX)

        # Data rows
        for r, row_data in enumerate(rows):
            is_alt = (r % 2 == 1)
            for c, val in enumerate(row_data):
                fill = LIGHT_BLUE_HEX if is_alt else None
                _fill_cell(table.cell(r + 1, c), val, color=BLACK, fill_hex=fill)

        self.doc.add_paragraph()
        return table

    def add_answer_table(self, headers, rows, answer_col_index=-1):
        """
        Add a table where one column (the answer column) is bold blue.

        Args:
            headers: list of header strings
            rows: list of lists of cell strings
            answer_col_index: index of the answer column (default: last column)
        """
        if answer_col_index < 0:
            answer_col_index = len(headers) + answer_col_index

        table = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER

        for i, h in enumerate(headers):
            _fill_cell(table.cell(0, i), h, bold=True, color=WHITE, size=SMALL_SIZE, fill_hex=BLUE_HEX)

        for r, row_data in enumerate(rows):
            is_alt = (r % 2 == 1)
            for c, val in enumerate(row_data):
                fill = LIGHT_BLUE_HEX if is_alt else None
                if c == answer_col_index:
                    _fill_cell(table.cell(r + 1, c), val, bold=True, color=BLUE, size=Pt(14), fill_hex=fill)
                else:
                    _fill_cell(table.cell(r + 1, c), val, color=BLACK, fill_hex=fill)

        self.doc.add_paragraph()
        return table

    def set_due_date(self, date_str):
        """Set the due date in the student info table (table index 1, row 1, col 2)."""
        table = self.doc.tables[1]
        _fill_cell(table.cell(1, 2), date_str, color=BLUE)

    def save(self, path):
        """Save the document."""
        self.doc.save(path)
        return path
