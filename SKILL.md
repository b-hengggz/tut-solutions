---
name: tut-solutions
description: Generate a solutions PDF for WIX1002-style Java tutorial/lab PDFs. One page per question containing the question text, a complete Java answer program, and an explanation. Use when the user gives a Lab/tutorial PDF (e.g. Lab-1002-XX.pdf) and asks for answers, solutions, or a solutions document.
---

# Tutorial Solutions Generator

Turn a Java lab/tutorial PDF into a polished solutions PDF: **exactly one page per question**, each page structured as Question → Answer (Java code) → Explanation.

## Workflow

1. **Extract the questions** from the source PDF:

```bash
python "$PDF_SKILL/scripts/pdf.py" extract.text "<lab pdf>" 
```

or directly with pdfplumber if the skill scripts are unavailable. Questions are numbered `1.`, `2.`, ... — keep the original wording and any formulas verbatim.

2. **Write the content data structure** — a Python list of dicts, one per question:

```python
dict(lab=2, n=1,
     q="question text, <br/> for line breaks, escape & as &amp;",
     code="complete Java program (indented with spaces, not tabs)",
     e="explanation with <b>...</b> for key terms")
```

3. **Generate the PDF** with the template script `generate_solutions.py` in this skill folder: copy it, replace the `QUESTIONS` list, and run it. The layout engine (styles, code box, footer, one-page-per-question loop with `PageBreak`) is already written — only edit the data.

4. **Verify the output**:
   - Page count must equal the question count. If a page overflows (one question spanning two pages), check which question spilled (extract first lines per page with pdfplumber), then compact that question's code (inline helper logic, drop redundant printing) and regenerate. Never shrink fonts below the defaults.
   - Run `pdf_qa.py` if available; WARN is acceptable (the "cover not full-bleed" warning is a false positive — this document has no cover by design).

## Layout rules (already in the template — do not change)

- A4, margins: 20mm left/right, 18mm top, 20mm bottom; body font Helvetica 10.5pt; code Courier 8.5pt.
- Each page: centered gray lab header → "Question N" title (Helvetica-Bold 13) → "Question" label (blue bold) → question paragraph → "Answer" label → code in a Table box (background #f1f5f9, border #cbd5e1, 10pt padding) → "Explanation" label → explanation paragraph.
- Footer: course name left, page number right.
- HTML entities: use `<br/>` for line breaks in question text, `<b>` for bold in explanations, and escape `&` as `&amp;`. Write `\u00b0` for the degree symbol and `\u221a` for √.

## Java answer conventions (WIX1002 course style)

- Use `Scanner` for input, `Random` for random numbers; import only what is used.
- Class name: `Lab<L><Q>` (e.g. `Lab2Q1`).
- Random ranges: `rand.nextInt(41) + 10` for 10–50 (bound exclusive, then shift). Mention the exclusivity in explanations when relevant.
- Two decimal places: `printf("%.2f%n", ...)`. Right-aligned integers: `%4d`.
- Explanations must cover: the core logic/algorithm, the tricky operators or formula transcription (e.g. `%` for digit extraction, integer vs floating-point division), and edge cases (0, negative sentinel, keyword collisions like `final`).
- Match the question's output format requirements exactly (decimal places, table alignment).

## Output

Save the PDF next to the source PDF as `<basename>-Solutions.pdf` (e.g. `Lab-1002-02.pdf` → `Lab-1002-Solutions.pdf`). When multiple lab PDFs are given in one request, combine all questions into one solutions PDF, grouping pages by lab, or produce one PDF per lab if the user prefers.
