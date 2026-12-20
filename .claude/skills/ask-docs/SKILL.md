---
name: ask-docs
description: Get a grounded answer against a doc collection
disable-model-invocation: false
argument-hint: '[collection] "your question"'
arguments: [collection, question]
allowed-tools:
  - Bash(curl -fsSL https://* -o /tmp/ask-docs/*)
  - Bash(mkdir -p /tmp/ask-docs)
  - Bash(grep *)
  - Bash(ls *)
  - Bash(uvx --from yq xq *)
  - Glob
  - Grep
  - Read
  - WebFetch
---

# Grounded answer from curated docs

<collection>$collection</collection>

<question>$question</question>

<available_collections>
!`ls -1 ~/.claude/docs-for-ai/collections`
</available_collections>

## Step 1. Check the collection

- If `<collection>` obviously doesn't belong to `<available_collections>`, stop and say so.
- If `<question>` clearly belongs to another collection (or only the web can answer it), stop and suggest the alternative with "🤔 ...".

## Step 2. Research the docs

Read the collection's index:

```bash
uvx --from yq xq -r --xml-force-list source '
  "local_file | title | description",
  (.docs_index.source[] | "\(.local_file) | \(.title) | \(.description)")
' ~/.claude/docs-for-ai/collections/$collection/INDEX.xml
```

Answer from the relevant local files. To follow a link, grep `local_file` for the last part of its path.

The collection is a curated subset, so a key doc may be missing. If its link, or the index's `llms.txt`, gives a raw `.md` URL, fetch it outside the collection:

```bash
mkdir -p /tmp/ask-docs
curl -fsSL <url> -o /tmp/ask-docs/<name>.md
```

Otherwise, WebFetch it.

## Step 3. Craft the answer

Grounded answer. Easy to scan in a TUI. Quote key lines when they're directly relevant. Use emojis where they help scanning.

<response_format>

```markdown
# [Question, tersely]

[grounded answer]

## References used
- Index and each local file read (full paths)
- Web URLs (fallback only)
```

</response_format>
