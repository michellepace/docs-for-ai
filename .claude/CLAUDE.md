# Docs for AI

Curated documentation collections — fetched directly when possible, else scraped via FireCrawl. Each collection's INDEX.xml routes an LLM reader to the right doc (via `/ask-docs`).

```text
collections/
└── <collection>/           # eg. nextjs/, clerk/, uv/
    ├── INDEX.xml
    ├── README.md
    └── *.{md,mdx,qmd,txt}  # Curated doc files
```

Every collection's `INDEX.xml` follows this exact schema, each leaf element on one line:

```xml
<docs_index>
  <source>
    <title>[curated source document title]</title>
    <description>[routing signal an LLM uses to pick this file]</description>
    <source_url>[document source url]</source_url>
    <local_file>[curated doc filename]</local_file>
    <curated_at>YYYY-MM-DD</curated_at>
  </source>
  <!-- One <source> entry per curated doc file -->
</docs_index>
```

Ignore `xdocs/` unless I reference it — personal notes, often stale.

## CLIs

```shell
uv run curate-doc --help             # Fetch a doc from a URL into a collection
uv run sync-index --help             # Re-sync a collection to its INDEX.xml
uv run update-descriptions --help    # Pipe file|description lines into INDEX.xml

scripts/run-claude-prompts.sh --help # Run prompt file as parallel Claude sessions
```

The `curate-doc` and `recurate-docs` skills call these `uv run` CLIs.

## Development

### Code Design

Elegant, pragmatic code that is a pleasure to maintain.

- **Names reveal intent:** functions, tests, variables, classes; consistent across the codebase
- **Focused functions and classes:** one responsibility each; compose, don't grow
- **Types and structure over prose:** encode meaning in signatures and data shapes

### Testing

Write sociable tests, so I can refactor with confidence.

- **Test what callers use**, not its helpers; test a helper directly only if it has many input cases, e.g. URL routing
- **Stub only the edges:** network, paid APIs, clock; use `tmp_path` for files
- **See each test fail for the right reason:** for a bug, before fixing it
- **One behaviour per test**, named so it needs no docstring; don't repeat coverage

### Commands

```shell
uv run pytest -m "not firecrawl"  # free tests (pre-commit)
uv run pytest                     # all tests; paid, hits FireCrawl (pre-push)
uv run pre-commit run --all-files # ruff, pyright, free tests, linters
```
