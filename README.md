# Enterprise Knowledge Layer

A local metadata catalog and the first component of the Open Data & AI Control Plane
(ODACP). The first catalog workflow will answer who owns `sales.orders`, what schema
was observed, and where that information came from.

Phase 1 establishes the Python package and automated checks. The catalog CLI,
fixture ingestion, and persistence schema are planned for Phase 2.

## Run the checks

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) 0.13.14 or
newer and [Python 3.15.3](https://www.python.org/downloads/release/python-3153/).
Run these commands from the repository root. uv selects the interpreter pinned
in `.python-version` and installs dependencies from `uv.lock`. If your uv
release supports downloading 3.15.3, `uv python install` can install it for you.

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pytest
```

GitHub Actions uses the same Python pin and locked dependencies.

The smoke tests check package installation and SQLite availability. The
[architecture decisions](docs/architecture.md) define the behavior for the first catalog slice.
