# Architecture decisions

The catalog stores observed asset metadata. A future data contract describes
what the producer promises. Keeping those records distinct lets a consumer
compare an observation with the contract for the same asset.

## Asset identity

Use the fixture's explicit logical identifier, `sales.orders`. Keep it stable
as the owner or schema changes. The identifier is scoped to the local catalog.
Decide how to qualify identifiers across environments when a second namespace
is needed.

## Metadata versions and provenance

Store immutable metadata revisions for each asset. Compare normalized owner and
schema metadata with the latest revision. Repeating an unchanged import keeps
the current revision. A schema or owner change creates a revision, including a
return to a previously observed schema.

Record the source identifier and ingestion time alongside each new revision.
Keep the ingestion time out of the comparison so retrying the import is
idempotent. Phase 2 should validate the complete fixture before writing and
perform the comparison and insert in one SQLite write transaction.

## Interface and storage

Start with a CLI using Python's standard library. Keep input parsing and output
formatting at the CLI boundary so future consumers can reuse the catalog
operations. Use SQLite through `sqlite3` for local durability and transactions.
A second storage backend or an HTTP interface can be evaluated when a consumer
requires it.

## Phase 2 acceptance criteria

- Import synthetic metadata for `sales.orders` and show the owner, schema,
  source, and revision through the CLI.
- Import the same fixture twice and verify that the revision count stays at one.
- Import a changed schema and verify that both revisions remain queryable.
- Reopen the catalog in another process to verify persistence.
