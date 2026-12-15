# AI 1: ChatGPT

- AI: ChatGPT
- Model: GPT-6
- Date: 2026-12-15

## Prompt

Write pytest tests for the calc.py module.
Use boundary value analysis, equivalence partitioning,
invalid input testing, and parametrize.

Test all four functions:
- letter_grade()
- gpa()
- scholarship()
- total_score()

Follow the specification in calc.py docstring.
Do not modify calc.py.

Identify any implementation behavior that violates
the specification. Preserve tests that detect hidden bugs
using pytest.mark.xfail(strict=True).
