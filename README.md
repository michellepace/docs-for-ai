# Curate Docs For AI (with Claude Code)

Curate documentation from any URL into your own collections. Then ask questions against a collection to get good, grounded answers.

<p align="left">
  <a href="images/curate-doc-usage.jpg">
    <img src="images/curate-doc-usage.jpg" alt="Terminal showing a three-step workflow: (1) run /curate-doc on a biome URL, (2) success output with the curated doc and new INDEX.xml entry, (3) /ask-docs queries the docs. Annotations mark each step." width="940">
  </a>
  <br>
  <em>(1) curate the doc → (2) stored and indexed → (3) ask Qs against the collection</em>
</p>
<br>

**Why good answers?** The data is cleaner: curated docs beat a raw web fetch or web search. The index forces focus: each collection has an `INDEX.xml` the LLM reader uses to find the docs relevant to your question.

**What is manual?** You need to hand-pick which URLs you want to curate. And every now and again, refresh.

**Curated Collection:**

```text
collections/
└── <collection>/           # eg. biome/, clerk/, uv/
    ├── INDEX.xml           # Routing index for targeted retrieval
    ├── README.md
    └── *.{md,mdx,qmd,txt}  # Curated doc files
```

---

## 📖 Usage

| I want to… | Command |
| :--------- | :------ |
| Ask a collection a question | `/ask-docs <collection> <question>` |
| Curate or refresh a doc | `/curate-doc <collection> <url>` |
| Refresh a whole collection | `/recurate-docs <collection>` |

Workflow:

```bash
# Add a doc — a new URL starts a collection or extends an existing one
/curate-doc tailwind https://tailwindcss.com/docs/theme

# Ask a question — the everyday command
/ask-docs tailwind Is my project using utility classes correctly?

# Refresh a doc — re-run the same URL to pull the latest content
/curate-doc tailwind https://tailwindcss.com/docs/theme

# Re-curate every doc in a collection at once
/recurate-docs tailwind
```

---

## 🚀 Setup

This will set up `/ask-docs`, `/curate-doc` and `/recurate-docs` to work anywhere — not just inside your repo.

```bash
# 1. Install uv and jq (jq is used by /ask-docs)
# 👉 https://docs.astral.sh/uv/getting-started/installation/
# 👉 https://jqlang.org/download/

# 2. Clone repository
git clone https://github.com/michellepace/docs-for-ai.git
cd docs-for-ai

# 3. Get free FireCrawl API key
# Visit: https://www.firecrawl.dev/app/api-keys

# 4. Add to your shell profile
echo 'export API_KEY_MCP_FIRECRAWL=your-api-key-here' >> ~/.zshrc
source ~/.zshrc  # Use ~/.bashrc if that's your shell

# 5. Install dependencies and git hooks (commit/push)
uv sync && uv run pre-commit install

# 6. Make the skills work anywhere
# anchor (run from repo root)
ln -sfn "$PWD" ~/.claude/docs-for-ai
# link each skill folder into your personal skills
mkdir -p ~/.claude/skills
ln -sfn ~/.claude/docs-for-ai/.claude/skills/{ask-docs,curate-doc,recurate-docs} ~/.claude/skills/

# print the absolute path for step 7 below
printf "\n 🌸 Use for step 7:\t" && readlink -f ~/.claude/docs-for-ai
```

**7. Let Claude read your collections from anywhere.** Add one line to your user settings (`~/.claude/settings.json`):

```json
{
  "permissions": {
    "additionalDirectories": ["<paste the path printed by step 6>"]
  }
}
```

**Tip:** GitHub, `.md` and `.txt` URLs are fetched for free. If a site's pages have `.md` twins, add its prefix to [direct-fetch-rules.toml](src/docs_for_ai/direct-fetch-rules.toml) so its pages are free too. Anything else is scraped by FireCrawl (paid).

---

## 📦 Repo Collections

My curations — a starting point. Keep what's useful, delete the rest, re-curate anytime to refresh.

| Collection | Collection Index | Description | Curated | Source |
| :--------- | :--------------- | :---------- | :------ | :----- |
| 📦 [`baileys/`](collections/baileys/) | 📄 [`INDEX.xml`](collections/baileys/INDEX.xml) | Unofficial WhatsApp Web client | 2026-12-14 | [Official](https://baileys.wiki) |
| 📦 [`biome/`](collections/biome/) | 📄 [`INDEX.xml`](collections/biome/INDEX.xml) | Fast linter/formatter | 2026-12-01 | [Official](https://biomejs.dev) |
| 📦 [`claudeai/`](collections/claudeai/) | 📄 [`INDEX.xml`](collections/claudeai/INDEX.xml) | Chat apps & connectors | 2026-12-18 | [Official](https://claude.com/docs/) |
| 📦 [`claudecode/`](collections/claudecode/) | 📄 [`INDEX.xml`](collections/claudecode/INDEX.xml) | Agentic coding tool | 2026-12-18 | [Official](https://code.claude.com/docs/) |
| 📦 [`claudeplat/`](collections/claudeplat/) | 📄 [`INDEX.xml`](collections/claudeplat/INDEX.xml) | Developer platform | 2026-12-18 | [Official](https://platform.claude.com/docs/) |
| 📦 [`clerk/`](collections/clerk/) | 📄 [`INDEX.xml`](collections/clerk/INDEX.xml) | Authentication | 2026-12-01 | [Official](https://clerk.com) |
| 📦 [`coderabbit/`](collections/coderabbit/) | 📄 [`INDEX.xml`](collections/coderabbit/INDEX.xml) | AI code review | 2026-12-01 | [Official](https://docs.coderabbit.ai) |
| 📦 [`convex/`](collections/convex/) | 📄 [`INDEX.xml`](collections/convex/INDEX.xml) | Reactive backend | 2026-12-19 | [Official](https://docs.convex.dev) |
| 📦 [`eslint/`](collections/eslint/) | 📄 [`INDEX.xml`](collections/eslint/INDEX.xml) | Linter (JS/TS) | 2026-12-17 | [2 sources](collections/eslint/README.md) |
| 📦 [`fastcheck/`](collections/fastcheck/) | 📄 [`INDEX.xml`](collections/fastcheck/INDEX.xml) | Property-based testing (JS/TS) | 2026-12-20 | [Official](https://fast-check.dev) |
| 📦 [`firecrawl/`](collections/firecrawl/) | 📄 [`INDEX.xml`](collections/firecrawl/INDEX.xml) | Web scraping for AI | 2026-12-16 | [Official](https://docs.firecrawl.dev) |
| 📦 [`grokbot/`](collections/grokbot/) | 📄 [`INDEX.xml`](collections/grokbot/INDEX.xml) | AI agent teammate | 2026-12-16 | [Official](https://docs.grok.com/grok-bot/overview) |
| 📦 [`grokbuild-app/`](collections/grokbuild-app/) | 📄 [`INDEX.xml`](collections/grokbuild-app/INDEX.xml) | AI coding IDE (was Cursor) | 2026-12-16 | [Official](https://docs.grok.com/build) |
| 📦 [`grokbuild-tui/`](collections/grokbuild-tui/) | 📄 [`INDEX.xml`](collections/grokbuild-tui/INDEX.xml) | AI coding TUI | 2026-12-16 | [Official](https://docs.grok.com/build/overview) |
| 📦 [`knip/`](collections/knip/) | 📄 [`INDEX.xml`](collections/knip/INDEX.xml) | Unused code finder (JS/TS) | 2026-12-18 | [Official](https://github.com/webpro-nl/knip/tree/main/packages/docs/src/content/docs) |
| 📦 [`lefthook/`](collections/lefthook/) | 📄 [`INDEX.xml`](collections/lefthook/INDEX.xml) | Git hooks manager | 2026-12-17 | [Official](https://github.com/evilmartians/lefthook/tree/master/docs) |
| 📦 [`marimo/`](collections/marimo/) | 📄 [`INDEX.xml`](collections/marimo/INDEX.xml) | Reactive Python notebooks | 2026-12-01 | [Official](https://docs.marimo.io) |
| 📦 [`mcp/`](collections/mcp/) | 📄 [`INDEX.xml`](collections/mcp/INDEX.xml) | AI integration standard | 2026-12-01 | [Official](https://modelcontextprotocol.io) |
| 📦 [`nextjs/`](collections/nextjs/) | 📄 [`INDEX.xml`](collections/nextjs/INDEX.xml) | React framework | 2026-12-01 | [Official](https://nextjs.org) |
| 📦 [`playwrightcli/`](collections/playwrightcli/) | 📄 [`INDEX.xml`](collections/playwrightcli/INDEX.xml) | Browser automation CLI | 2026-12-18 | [Official](https://github.com/microsoft/playwright.dev/tree/main/agent-cli) |
| 📦 [`prettier/`](collections/prettier/) | 📄 [`INDEX.xml`](collections/prettier/INDEX.xml) | Opinionated code formatter | 2026-12-17 | [Official](https://github.com/prettier/prettier/tree/main/docs) |
| 📦 [`rich/`](collections/rich/) | 📄 [`INDEX.xml`](collections/rich/INDEX.xml) | Terminal text formatting | 2026-12-01 | [Official](https://rich.readthedocs.io) |
| 📦 [`shiny/`](collections/shiny/) | 📄 [`INDEX.xml`](collections/shiny/INDEX.xml) | Python web apps | 2026-12-16 | [Official](https://shiny.posit.co/py/) |
| 📦 [`tailwind/`](collections/tailwind/) | 📄 [`INDEX.xml`](collections/tailwind/INDEX.xml) | CSS framework | 2026-12-01 | [Official](https://tailwindcss.com/docs/) |
| 📦 [`ty/`](collections/ty/) | 📄 [`INDEX.xml`](collections/ty/INDEX.xml) | Python type checker (Astral) | 2026-12-14 | [Official](https://docs.astral.sh/ty/) |
| 📦 [`uisdk/`](collections/uisdk/) | 📄 [`INDEX.xml`](collections/uisdk/INDEX.xml) | Accessible UI behaviors (Vercel) | 2026-12-16 | [Official](https://ui-sdk.dev/docs) |
| 📦 [`uisdk-components/`](collections/uisdk-components/) | 📄 [`INDEX.xml`](collections/uisdk-components/INDEX.xml) | UI SDK React components (Vercel) | 2026-12-16 | [Official](https://ui-sdk.dev/docs/react/components) |
| 📦 [`uv/`](collections/uv/) | 📄 [`INDEX.xml`](collections/uv/INDEX.xml) | Python package manager (Astral) | 2026-12-18 | [Official](https://github.com/astral-sh/uv/tree/main/docs) |
| 📦 [`vercel/`](collections/vercel/) | 📄 [`INDEX.xml`](collections/vercel/INDEX.xml) | Deployment platform | 2026-12-01 | [Official](https://vercel.com) |
| 📦 [`vercelboard/`](collections/vercelboard/) | 📄 [`INDEX.xml`](collections/vercelboard/INDEX.xml) | Message board for agents | 2026-12-17 | [Official](https://vercel.com/docs/board) |
| 📦 [`vitest/`](collections/vitest/) | 📄 [`INDEX.xml`](collections/vitest/INDEX.xml) | Testing framework | 2026-12-19 | [Official](https://vitest.dev) |
| 📦 [`zustand/`](collections/zustand/) | 📄 [`INDEX.xml`](collections/zustand/INDEX.xml) | React state management | 2026-12-01 | [Official](https://zustand.docs.pmnd.rs) |

---

## 🏗️ How This Repo Works

**Workflow:** `/curate-doc <collection> <url>` runs a Python script that fetches the source URL → writes the curated doc file → adds a `collections/<collection>/INDEX.xml` entry with a `PLACEHOLDER` description → Claude Code fills in the description.

The `/curate-doc` skill always regenerates the description, whereas `/recurate-docs` only regenerates descriptions for files with content changes.

**Source routing:** A doc is fetched directly when its URL is a GitHub blob, ends in `.md`/`.txt`, or matches a [direct-fetch-rules.toml](src/docs_for_ai/direct-fetch-rules.toml) rule; otherwise FireCrawl scrapes it.

<p align="left">
  <a href="images/curate-doc-routing.jpg">
    <img src="images/curate-doc-routing.jpg" alt="Flowchart: curate-doc tries four routes in order — GitHub raw twin, rule-matched .md twin, raw .md or .txt as-is (all free), then a paid FireCrawl scrape as last resort." width="350">
  </a>
  <br>
  <em>Routing illustrated</em>
</p>
<br>

**INDEX.xml Schema:**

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

---

## 📝 TODO

Regenerate "Descriptions":

- Get status `uv run scripts/collection_status.py`
- Framing shifted from "semantic search" to **LLM routing**, re-curate all.

`scripts/run-claude-prompts.sh`

- Bulk-curates from a prompt file (`/curate-doc <collection> <url>` per line), one `claude -p` session each; use `jobs=1` for one collection to avoid `INDEX.xml` edit races.
- One day to replace `/recurate-docs` and `sync-index`... maybe (look deeply).

direct-fetch-rules.toml

- need a new one for `collections/uv/README.md` case
- has to read the page, 404 doesn't always work
- test on https://www.mintlify.com/docs/quickstart
