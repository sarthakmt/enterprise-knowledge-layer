# Metadata fixtures

Each UTF-8 JSON file describes one observation of a dataset's metadata. The
examples contain synthetic metadata only.

- `asset_id` is the stable logical identifier within this catalog.
- `owner` is the name of the responsible team.
- `source` identifies where the metadata was observed.
- `columns` is an ordered, nonempty array. Each entry has a unique `name`,
  a logical `type` such as `integer`, `decimal`, or `string`, and a boolean
  `nullable` flag.

Use nonempty strings for identifiers, names, and logical types. The array
order represents the observed column order. Types describe metadata for the
catalog, so the input can come from sources with different storage systems.

[The initial fixture](../examples/sales.orders.v1.json) describes two columns.
[The changed fixture](../examples/sales.orders.v2.json) adds the nullable
`currency_code` column. Both fixtures identify the same asset, owner, and
source. The filenames indicate demo order. The catalog will assign revisions
and ingestion times when it writes a changed observation.

## Planned ingestion flow

```mermaid
flowchart LR
    Fixture[JSON metadata fixture] --> Validation[Validate metadata]
    Validation --> Catalog[Compare with latest revision]
    Catalog --> Store[(SQLite revision history)]
```

See the [architecture decisions](architecture.md) for retry behavior and the
transaction boundary. Validation and persistence are planned for later changes.
