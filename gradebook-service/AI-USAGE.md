# AI Usage Declaration

## What AI generated
- Assisted in setting up `report.py`, `tests/test_report.py`, and `NOTES.md` from the Lab 07 specification.
- Generated the step-by-step refactorings in `report.py` (variable renames, `weighted_score`, `letter_grade`, named grade constants, and f-string formatting).
- Generated the formatted `.docx` lab report and assisted with Git/GitHub workflow commands.

## What I checked
- Verified `pytest` passed all 40 tests after every individual refactoring step without modifying `tests/test_report.py`.
- Verified `ruff check` and `mypy report.py` passed cleanly.
- Verified `git log --oneline -- tests/test_report.py` shows only the single initial commit.

## What I rejected and why
- Rejected any modifications to `tests/test_report.py` or test assertions, as the lab requires the test suite to remain untouched as a safety net.
- Rejected altering existing unrelated files outside the scope of the `report.py` refactoring tasks.
