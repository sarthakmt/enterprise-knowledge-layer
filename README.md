# Enterprise Knowledge Layer

A local metadata catalog and the first component of the Open Data & AI Control Plane
(ODACP). The first catalog workflow will answer who owns `sales.orders`, what schema
was observed, and where that information came from.

Phase 1 establishes the Python package and automated checks. The catalog CLI,
fixture ingestion, and persistence schema are planned for Phase 2.

## Run the checks

Use Python 3.12, the version exercised by GitHub Actions. Run from the repository root.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install ".[dev]"
python -m ruff check .
python -m ruff format --check .
python -m pytest
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`
after creating the environment with `py -3.12 -m venv .venv`.

The smoke tests check package installation and SQLite availability. The
[architecture decisions](docs/architecture.md) define the behavior for the first catalog slice.
