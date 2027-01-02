---
name: curate-doc
description: Curate a source URL into a collection
disable-model-invocation: false
argument-hint: "<collection-name> <url>"
arguments: [collection, source_url]
model: claude-opus-5-5
allowed-tools:
  - Bash(find *)
  - Bash(printf *)
  - Bash(uv run --directory * curate-doc *)
  - Bash(uv run --directory * update-descriptions *)
  - Read
---

# Curate a source URL into a collection

Existing collections: !`printf '<existing_collections>\n'; find ~/.claude/docs-for-ai/collections -mindepth 1 -maxdepth 1 -type d -printf '%f\n'; printf '</existing_collections>\n'`

## Step 1. Validate user input

Weigh collection `$collection` and URL `$source_url` against the existing collections. If something looks off, steer the user to what they likely *intended* and await confirmation:

```markdown
## 🤔 {the problem, short}

{just enough to confirm your recommendation}
```

Otherwise move on:

```markdown
## 🙂 Super! Curating {what the doc covers} into collections/{collection}/...
```

## Step 2. Run the script

```bash
uv run --directory ~/.claude/docs-for-ai curate-doc "collections/$collection" "$source_url"
```

Errors print actionable info. Propose fixes but await user approval; continue only once it prints `🏁 Success!`.

## Step 3. Write the description

Skip to Step 4 unless `description:` says `PLACEHOLDER (pending)`.

Read `~/.claude/docs-for-ai/.claude/skills/curate-doc/description-rules.md` and the **whole** curated doc (for an `llms.txt`, just `wc -lc` and skim its headings). Write a description to sit beside the report's `title:`, then pipe it in:

```bash
uv run --directory ~/.claude/docs-for-ai update-descriptions "collections/$collection" <<'EOF'
overview-shiny-for-python.md|Description for doc on single line
EOF
```

## Step 4. Report success

Use this format, filling each slot from the scripts' output:

```markdown
## ✨ Curation Success!

🎯 What happened
- Collection: [report if it's a new collection too]
- Source URL: `<url: line>`
- [Created/Overwrote] doc: `<doc: path>`
- [Indexed/Reindexed] index: `<index: path>`
- Description: <N words ✓, kept, or publisher summary>

"*<description, if written>*"
```
