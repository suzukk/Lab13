# AI 1 — ChatGPT: Давталтын prompt

- AI: ChatGPT
- Model: GPT-6
- Огноо: 2026-12-19
- Тайлбар: Өмнөх тестүүдийн үр дүнг харгалзан нэмэлт заагийн тест боловсруулах prompt.

## Prompt

Review the existing pytest tests for calc.py and the test results.

Add independent boundary-value tests for:
- scholarship() threshold values around GPA and credit limits;
- total_score() component minimum and maximum values;
- the lab score upper boundary of 40.

Follow the specification in calc.py.
Do not modify calc.py.
Do not remove existing tests.
Do not mark a test as xfail unless it demonstrates a real implementation defect.
Explain each newly added test and identify whether a failure is caused by the test or by the implementation.
