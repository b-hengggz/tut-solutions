# tut-solutions

A skill for generating solutions PDFs for WIX1002 Fundamentals of Programming (Java) tutorial/lab PDFs.

Each question gets exactly one page containing:

1. **Question** — the original question text, including any given formulas
2. **Answer** — a complete, working Java program in a styled code box
3. **Explanation** — the core logic, tricky operators, and edge cases

## Files

- `SKILL.md` — skill instructions (trigger, workflow, layout rules, Java conventions)
- `generate_solutions.py` — ReportLab template script; replace the `QUESTIONS` list and `OUTPUT_PDF`, then run it

## Usage

Give an assistant with this skill installed a lab PDF (e.g. `Lab-1002-02.pdf`) and ask for solutions. See SKILL.md for the full workflow.

## Requirements

- Python 3 with `reportlab` and `pdfplumber` (for extracting question text from the source PDF)
