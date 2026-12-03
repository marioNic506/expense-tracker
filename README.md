# Expense Tracker

Personal expense tracker built with **Clean Architecture**. It registers expenses and monitors a monthly budget per category, raising alerts when a budget is near its limit or exceeded.

## Author

- Name: Mario Javier Vargas
- GitHub: [marioNic506](https://github.com/marioNic506)
- Course: Software Architecture, Practice 1 (Clean Architecture)

## Personalized business rules

Calculated from the author's ID number (D1 = 4, D2 = 7):

| Rule | Formula | Value |
|---|---|---|
| Alert threshold | 70 + D1 | 74 % |
| Maximum amount per expense | (D2 + 1) x 100 | 800 Bs |

Both values are defined once in `src/expense_tracker/domain/rules.py`.

Categories: `alimentacion`, `transporte`, `educacion`, `ocio`, `salud`.

## Features (use cases)

1. Define a monthly budget for a category (amount greater than zero).
2. Register an expense (amount, category, date, description). Returns the alert `CERCA DEL LÍMITE` or `EXCEDIDO` when applicable.
3. List the expenses of a month, with an optional category filter.
4. Monthly summary per category: spent, budget, remaining and status (`OK`, `CERCA DEL LÍMITE`, `EXCEDIDO`, `SIN PRESUPUESTO`).

## Tool versions

| Tool | Version |
|---|---|
| Python | 3.14.7 |
| pip | 26.3 |
| pytest | 9.2.0 |
| ruff | 0.17.6 |
| import-linter | 2.17 |
| Git | 2.51.0 |
| VS Code | 1.149.0 |

The project has no runtime dependencies (standard library only: `sqlite3`, `argparse`, `json`).

## Installation

```powershell
git clone https://github.com/marioNic506/expense-tracker.git
cd expense-tracker
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

On Linux or macOS, activate the environment with `source .venv/bin/activate`.

## Usage

```powershell
python -m expense_tracker set-budget alimentacion 1000
python -m expense_tracker add-expense 100 alimentacion 2026-12-01 "Lunch"
python -m expense_tracker list 2026-12
python -m expense_tracker list 2026-12 --category alimentacion
python -m expense_tracker summary 2026-12
python -m expense_tracker --format json summary 2026-12
```

## Configuration

All settings are optional environment variables:

| Variable | Default | Values |
|---|---|---|
| `EXPENSE_STORAGE` | `sqlite` | `sqlite`, `memory` |
| `EXPENSE_DB_PATH` | `expenses.db` | any file path |
| `EXPENSE_FORMAT` | `text` | `text`, `json` |
| `EXPENSE_AUTHOR` | `Mario Javier Vargas` | any text |

The `--format text|json` command-line option overrides `EXPENSE_FORMAT`.
Example (PowerShell): `$env:EXPENSE_STORAGE="memory"`.

## Tests and quality checks

```powershell
pytest                      # run the tests
ruff format .               # format the code
ruff check .                # run the linter
lint-imports                # verify the dependency rule
```

The same checks run automatically in GitHub Actions (`.github/workflows/ci.yml`).

## Project structure

```
expense-tracker/
├── src/expense_tracker/
│   ├── domain/            # Entities, business rules, errors
│   ├── application/       # Use cases, DTOs, repository interface
│   ├── adapters/          # Controller, presenters, in-memory repository
│   └── infrastructure/    # CLI, SQLite repository, composition root
├── tests/
├── docs/                  # Layer diagram
├── .github/workflows/     # CI pipeline
├── .gitignore
├── pyproject.toml
└── README.md
```

## Layer diagram

Dependencies point inward only. This is enforced automatically by import-linter.

```mermaid
flowchart TB
  I["infrastructure: CLI, SQLite repository, composition root"] --> A["adapters: controller, presenters, in-memory repository"]
  A --> U["application: use cases, DTOs, repository interface"]
  U --> D["domain: entities and business rules"]
```

## Sources

- Robert C. Martin, *Clean Architecture: A Craftsman's Guide to Software Structure and Design*.
- Python documentation: https://docs.python.org/3/
- pytest documentation: https://docs.pytest.org/
- Ruff documentation: https://docs.astral.sh/ruff/
- import-linter documentation: https://import-linter.readthedocs.io/
- GitHub Actions documentation: https://docs.github.com/actions
