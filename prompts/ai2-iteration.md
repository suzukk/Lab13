# AI 2 — Claude: Давталтын prompt

- AI: Claude
- Model: Claude Sonnet 5.5 (өмнөх prompt файлд тэмдэглэсэн хувилбар)
- Огноо: 2026-12-19
- Тайлбар: Өмнөх тестүүдийн үр дүнг харгалзан нэмэлт заагийн тест боловсруулах prompt.

## Prompt

Review the existing pytest tests for calc.py and their results.

Add additional independent boundary-value tests for:
- scholarship() GPA and credit thresholds;
- total_score() component boundaries;
- the invariant that a valid total score must remain between 0 and 100.

The specification states that the lab score range is 0 to 40.
Do not modify calc.py.
Do not remove existing tests.
For every failing test, explain the expected behavior, actual behavior, and whether the failure is caused by the test or by the implementation.
