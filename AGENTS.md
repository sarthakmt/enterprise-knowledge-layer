# Enterprise Knowledge Layer

Read the README and docs/architecture.md before changing the catalog.

- Use the Python standard library for runtime code where it meets the requirement.
- Keep catalog and storage logic callable independently of the CLI.
- Use synthetic metadata in tests and examples.
- Record changes to asset identity, versioning, or provenance in the architecture document.
- Run `uv sync --locked` before checks.
- Run `uv run --locked ruff check .`, `uv run --locked ruff format --check .`, and
  `uv run --locked pytest`.
