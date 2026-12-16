# tut-solutions

A skill that generates solutions PDFs for WIX1002 Fundamentals of Programming (Java) tutorial/lab PDFs.

Each question gets exactly one page containing:

1. **Question** — the original question text, including any given formulas
2. **Answer** — a complete, working Java program in a styled code box
3. **Explanation** — the core logic, tricky operators, and edge cases

## Install

Copy or clone this folder into your tool's skills directory (e.g. `.agents/skills/` or `.cursor/skills/`), then invoke it as `/tut-solutions <lab.pdf>` or just attach a lab PDF and ask for solutions.

## Files

```
tut-solutions/
├── SKILL.md                     # skill instructions (trigger, workflow, layout rules, Java conventions)
├── scripts/
│   └── generate_solutions.py    # ReportLab template; edit QUESTIONS + OUTPUT_PDF and run
└── examples/
    └── questions_example.py     # worked sample of the QUESTIONS dict format
```

## Requirements

- Python 3 with `reportlab` (PDF generation) and `pdfplumber` (extracting question text from the source PDF)

```bash
pip install reportlab pdfplumber
```

## Example

Given `Lab-1002-02.pdf` with 6 questions, the skill produces `Lab-1002-02-Solutions.pdf` — 6 pages, one per question, each with the question, a Java answer, and an explanation. The lab number is always kept in the output filename so different labs never overwrite each other.

## License

MIT — see [LICENSE](LICENSE).
