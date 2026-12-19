# Docs for AI

Curated documentation collections.

Ignore `xdocs/` unless I reference it (stale notes).

## Collections

Each `collections/{collection}/INDEX.xml` routes a reader to the right doc, with this schema:

```xml
<docs_index>
  <source>
    <title>…</title>
    <description>…</description>
    <source_url>…</source_url>
    <local_file>{slug}.{md|mdx|qmd|txt|rst.txt}</local_file>
    <curated_at>YYYY-MM-DD</curated_at>
  </source>
  <!-- One <source> entry per curated doc file -->
</docs_index>
```

To read `INDEX.xml` without the XML noise:

```shell
uvx --from yq xq -r --xml-force-list source '
  "local_file | title | description",
  (.docs_index.source[] | "\(.local_file) | \(.title) | \(.description)")
' collections/{collection}/INDEX.xml
```

## CLIs

```shell
uv run curate-doc --help
uv run sync-index --help # re-curate a collection
uv run update-descriptions --help
```

## Development

### Code Design

- **One responsibility per function or class:** compose, don't grow
- **Types and structure over prose:** encode meaning in signatures and data shapes

### Testing

Write sociable tests, so I can refactor with confidence.

- **Test what callers use**, not its helpers; test a helper directly only if it has many input cases, e.g. URL routing
- **Stub only the edges:** network, paid APIs, clock; use `tmp_path` for files
- **See each test fail for the right reason:** for a bug, before fixing it
- **One behaviour per test**, named so it needs no docstring; don't repeat coverage

### Commands

```shell
uv run pytest -m "not firecrawl" # free
uv run pytest # with paid firecrawl (pre-push)
uv run pre-commit run --all-files
```
