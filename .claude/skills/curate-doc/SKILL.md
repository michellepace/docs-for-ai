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

User input:

- collection: `$collection`
- source URL: `$source_url`

Weigh `$collection` and `$source_url` against the existing collections. Spot what the user likely got wrong and steer them to what they *intended*. Suggest what makes sense in a few words, make it quick and easy to read. Await confirmation.

If something's off:

```markdown
## 🤔 {short and easy to scan}

{Just enough info to help the user confirm a recommendation}
```

Otherwise if the input is sane, print a success message and move on:

```markdown
## 🙂 Super! Curating Shiny doc to collections/shiny/ collection...
```

## Step 2. Run the script

```shell
uv run --directory ~/.claude/docs-for-ai curate-doc "collections/$collection" "$source_url"
```

Errors print actionable info. Propose fixes but await user approval; proceed ONLY on `🏁 Success!`.

## Step 3. Write the description

Run this step only if `description:` says `PLACEHOLDER (pending)`; otherwise go to Step 4.

Two reads feed the write:

1. `~/.claude/docs-for-ai/.claude/skills/curate-doc/description-rules.md` — the rules to follow.
2. The **full** curated doc (however large) — what you're describing.

The report's `title:` line is the `<title>` your description must complement.

Then pipe the description straight in — the quoted `<<'EOF'` keeps apostrophes and backticks shell-safe:

```shell
uv run --directory ~/.claude/docs-for-ai update-descriptions "collections/$collection" <<'EOF'
overview-shiny-for-python.md|Description for doc on single line
EOF
```

## Step 4. Report success

Report completion in this format, filling each slot from the scripts' output:

<report_format>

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

</report_format>
