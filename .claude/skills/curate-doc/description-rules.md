# Writing INDEX.xml descriptions

`INDEX.xml` lists every doc in a collection with its title and a short description, so Claude can see what each doc holds without reading it. Claude scans them all at once to decide which docs to open for a user's question.

A description is an accurate, specific view of what the doc holds. For an `llms.txt`, use the format in "`llms.txt` files" instead.

Do:

- Say what the doc is about overall, judged from the whole doc
- Add what the title doesn't make obvious, especially problems and gotchas
- If it's a large reference to search rather than read whole, say so
- Keep it brief but useful: most docs need 10–20 words
- Put literals in `backticks`

Don't:

- Restate the title or the collection's topic
- List the doc's functions, options or sections: a list reads as all it holds

## Examples

A list versus a specific view:

```xml
<!-- uv collection -->
<title>Running scripts</title>
<!-- ❌ Bad: a list of options reads as all the doc holds -->
<description>Run scripts with `uv run`, `--with`, `--python`, inline `# /// script` metadata, `--no-project` and `uv lock --script`.</description>
<!-- ✅ Good: what it covers, including the gotcha -->
<description>Give a one-file script its own dependencies and Python version, keep a surrounding project out, and lock it.</description>
```

Good descriptions from other collections. Borrow the approach, not the wording.

```xml
<!-- claudecode collection -->
<title>Code intelligence plugins</title>
<description>Install a language server plugin so Claude sees type errors after edits and navigates code by symbol, and answer the LSP plugin recommendation dialog.</description>

<!-- claudeai collection -->
<title>Lazy authentication for MCP servers</title>
<description>Let users call public tools immediately and defer OAuth until a protected tool is actually invoked.</description>

<!-- vercel collection -->
<title>CLI Workflows</title>
<description>End-to-end workflows that show how to compose Vercel CLI commands into complete debugging, deployment, and recovery sessions.</description>

<!-- claudecode collection: a large reference, so it says so -->
<title>Plugin manifest reference</title>
<description>Complete reference for `plugin.json`: every field with its type and default, accepted path forms, and the `userConfig` and environment variable schemas.</description>

<!-- uv collection -->
<title>Caching</title>
<description>Why a local package's changed version or dependencies aren't picked up, and fixing it with `cache-keys` or `--refresh`.</description>
```

## `llms.txt` files

Write only "The site's `llms.txt`: {what it links}. {N} lines, {N} bytes." Get the size from `wc -lc`. Name the site only if it covers more than the collection.

```xml
<!-- fastcheck collection -->
<description>The site's `llms.txt`: each doc page and API symbol. 354 lines, 64391 bytes.</description>

<!-- grokbot collection: covers the whole site -->
<description>The site's `llms.txt`: each page on docs.grok.com, not just Grok Bot. 674 lines, 75786 bytes.</description>
```

## Final review

Count the words you drafted and review the do and don't lists one more time. Anything to improve one last time?
