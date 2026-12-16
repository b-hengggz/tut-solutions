---
name: tut-solutions
description: >
  Generate a solutions PDF for WIX1002-style Java tutorial/lab PDFs (e.g.
  Lab-1002-02.pdf). Each question gets exactly one page containing the question
  text, a complete Java answer program, and an explanation. Use when the user
  attaches or references a lab/tutorial PDF with numbered programming questions
  and asks for answers, solutions, worked solutions, or a solutions document.
argument-hint: "[lab.pdf ...]  (one or more WIX1002 lab PDFs)"
version: 1.1.0
license: MIT
---

# Tutorial Solutions Generator

Turn a Java lab/tutorial PDF into a polished solutions PDF: **exactly one page per question**, each page structured as Question → Answer (Java code) → Explanation.

## Workflow

1. **Extract the questions** from the source PDF:

```bash
python "$PDF_SKILL/scripts/pdf.py" extract.text "<lab pdf>"
```

or directly with pdfplumber if the skill scripts are unavailable. Questions are numbered `1.`, `2.`, ... — keep the original wording and any formulas verbatim.

2. **Write the content data structure** — copy `scripts/generate_solutions.py` to a working directory and replace the `QUESTIONS` list with one dict per question:

```python
dict(lab=2, n=1,
     q="question text, <br/> for line breaks, escape & as &amp;",
     code="complete Java program (indented with spaces, not tabs)",
     e="explanation with <b>...</b> for key terms")
```

See `examples/questions_example.py` for a fully worked sample of three questions.

3. **Set the output path** in the script's `OUTPUT_PDF` constant. Naming convention (do not deviate — it prevents different labs overwriting each other):

```
Lab-1002-02.pdf → Lab-1002-02-Solutions.pdf
```

Keep the full lab number in the output name. The PDF metadata title is derived automatically from the labs present in `QUESTIONS`.

4. **Generate the PDF** by running the edited script. The layout engine (styles, code box, footer, one-page-per-question loop with `PageBreak`) is already written — only edit the data, `OUTPUT_PDF`, and optionally `PDF_AUTHOR`.

5. **Verify the output**:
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

Save the PDF next to the source PDF as `<basename>-Solutions.pdf`, keeping the lab number (e.g. `Lab-1002-02.pdf` → `Lab-1002-02-Solutions.pdf`). When multiple lab PDFs are given in one request, combine all questions into one solutions PDF named `Lab-<term>-LabA-LabB-Solutions.pdf` (e.g. `Lab-1002-02-04-Solutions.pdf`), grouping pages by lab, or produce one PDF per lab if the user prefers.
