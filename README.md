# Software Construction Lab

Python software engineering coursework covering refactoring, business logic, validation and automated testing.

![Language](https://img.shields.io/badge/Project-Python-2563eb) ![Scope](https://img.shields.io/badge/Scope-Academic%20project-64748b)

## Features

- Order subtotal, member discounts and shipping.
- hello exercise.
- nested gradebook service.
- unit, HTTP, boundary and property-test examples..

## Architecture

```mermaid
flowchart TD
    Exercises --> Orders[Order calculations] --> UnitTests[Root tests]
    Exercises --> Gradebook[Nested gradebook service] --> ServiceTests[Service tests]
```

`src/` and `tests/` hold root exercises. `gradebook-service/` contains the separate service and its tests; `tools/check_trailing_slash.py` is a lab utility.

## Getting started

Clone the repository and open its root in a terminal. Windows commands below assume Python, Node.js or a GCC C++ compiler is available as appropriate.

```powershell
git clone https://github.com/burzy1/software-construction-lab.git
cd software-construction-lab
python -m pip install pytest hypothesis
python -m pytest -q tests
cd gradebook-service
python gradebook.py 8000
```

Use fictional records on a trusted local network; the server has no authentication.

## Verification

**Source snapshot result:** Root tests: 2 passed. Nested service: 35 passed excluding test_properties.py; full collection blocked by missing hypothesis.

To reproduce the relevant check (run from the appropriate source directory):

```text
python -m pytest -q tests
cd gradebook-service
python -m pytest -q
```

## Limitations and future improvements

Coursework, not a production service. The nested gradebook is related to the standalone repo but differs in source and tests. Tracked __pycache__ files and UTF-16 requirements should be cleaned separately.

## Author

[Burhan Ahmad](https://github.com/burzy1) — Software Engineering student.

## License

No new license is granted by this documentation. Check the repository for existing licensing terms before redistribution.

<!-- verified-visuals -->
## Application preview

![Application preview](docs/execution.png)

Actual execution output rendered as a terminal-style image. See [raw output](docs/run-output.txt) for the full transcript.

<!-- project-insights:begin -->
## Project Insights

![Repository analytics: language distribution and weekly commits](docs/project-insights/dashboard.svg)

Statistics are refreshed weekly using GitHub repository data and default-branch commit history. Language percentages are based on GitHub-reported bytes; activity includes documentation changes and excludes automated analytics refresh commits. These are activity metrics, not code coverage or production-readiness scores.

[View repository activity](https://github.com/burzy1/software-construction-lab/graphs/commit-activity) | [Refresh workflow](https://github.com/burzy1/software-construction-lab/actions/workflows/project-insights.yml)
<!-- project-insights:end -->

<!-- engineering-quality:begin -->
## Engineering Quality

[![Engineering Quality](https://github.com/burzy1/software-construction-lab/actions/workflows/engineering-quality.yml/badge.svg?branch=main)](https://github.com/burzy1/software-construction-lab/actions/workflows/engineering-quality.yml)

Pytest and measured XML coverage; Ruff and installed dependency audit are advisory. Coverage includes files discovered by coverage.py; no minimum threshold is enforced. See [quality checks and limitations](docs/QUALITY.md). A green badge indicates the required CI checks passed, not production readiness.
<!-- engineering-quality:end -->
