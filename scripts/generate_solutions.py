# One page per question: question, answer (Java code), explanation.
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, PageBreak, Table, TableStyle, Preformatted)

QUESTIONS = [
# Add question dicts here, one per question:
# dict(lab=2, n=1,
#      q="question text with <br/> line breaks, & escaped as &amp;",
#      code="complete Java program",
#      e="explanation with <b>key terms</b>"),
]


BODY = 10.5
MONO = 8.5

styles = dict(
    header=ParagraphStyle('header', fontName='Helvetica-Bold', fontSize=9,
                          textColor=colors.HexColor('#64748b'), alignment=1,
                          spaceAfter=10),
    title=ParagraphStyle('title', fontName='Helvetica-Bold', fontSize=13,
                         textColor=colors.HexColor('#0f172a'), spaceAfter=8,
                         leading=17),
    qlabel=ParagraphStyle('qlabel', fontName='Helvetica-Bold', fontSize=BODY,
                          textColor=colors.HexColor('#1e40af'), spaceBefore=2, spaceAfter=4),
    qtext=ParagraphStyle('qtext', fontName='Helvetica', fontSize=BODY, leading=15,
                         textColor=colors.HexColor('#1e293b'), spaceAfter=10),
    elabel=ParagraphStyle('elabel', fontName='Helvetica-Bold', fontSize=BODY,
                          textColor=colors.HexColor('#1e40af'), spaceBefore=8, spaceAfter=4),
    etext=ParagraphStyle('etext', fontName='Helvetica', fontSize=BODY, leading=14.5,
                         textColor=colors.HexColor('#334155')),
)
code_style = ParagraphStyle('code', fontName='Courier', fontSize=MONO, leading=MONO + 2.6,
                            textColor=colors.HexColor('#0f172a'))
code_box = TableStyle([
    ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f1f5f9')),
    ('BOX', (0, 0), (-1, -1), 0.6, colors.HexColor('#cbd5e1')),
    ('LEFTPADDING', (0, 0), (-1, -1), 10),
    ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
])

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(colors.HexColor('#94a3b8'))
    canvas.drawString(doc.leftMargin, 12 * mm, "WIX1002 Fundamentals of Programming - Tutorial Solutions")
    canvas.drawRightString(A4[0] - doc.leftMargin, 12 * mm, "Page %d" % doc.page)
    canvas.restoreState()

OUTPUT_PDF = r"<OUTPUT PATH HERE>.pdf"
PDF_AUTHOR = "ILMUcode"   # change to your name if you want a different metadata author

_labs = sorted({q['lab'] for q in QUESTIONS})
_labs_str = " & ".join(str(l) for l in _labs) if len(_labs) <= 3 \
        else ", ".join(str(l) for l in _labs[:-1]) + " & " + str(_labs[-1])

doc = BaseDocTemplate(OUTPUT_PDF,
                      pagesize=A4, title="WIX1002 Lab %s - Questions, Answers and Explanations" % _labs_str,
                      author=PDF_AUTHOR, subject="Java tutorial solutions with explanations",
                      leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=20 * mm)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
doc.addPageTemplates([PageTemplate(id='main', frames=[frame], onPage=footer)])

story = []
avail_w = doc.width
for q in QUESTIONS:
    story.append(Paragraph("WIX1002 FUNDAMENTALS OF PROGRAMMING  -  LAB %d" % q['lab'], styles['header']))
    story.append(Paragraph("Question %d" % q['n'], styles['title']))
    story.append(Paragraph("Question", styles['qlabel']))
    story.append(Paragraph(q['q'], styles['qtext']))
    story.append(Paragraph("Answer", styles['qlabel']))
    code_table = Table([[Preformatted(q['code'], code_style)]], colWidths=[avail_w])
    code_table.setStyle(code_box)
    story.append(code_table)
    story.append(Paragraph("Explanation", styles['elabel']))
    story.append(Paragraph(q['e'], styles['etext']))
    story.append(PageBreak())
if story[-1].__class__ is PageBreak:
    story.pop()

doc.build(story)
print("done")
