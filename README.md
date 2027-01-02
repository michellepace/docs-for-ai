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

| Collection | Index | Description | Curated |
| :--------- | :---: | :---------- | :------ |
| 📦 [`baileys/`](collections/baileys/) | [📄](collections/baileys/INDEX.xml) | Unofficial WhatsApp library (TS) | 2027-01-02 |
| 📦 [`biome/`](collections/biome/) | [📄](collections/biome/INDEX.xml) | Linter & formatter (JS/TS) | 2026-12-28 |
| 📦 [`claudeai/`](collections/claudeai/) | [📄](collections/claudeai/INDEX.xml) | Claude apps, connectors & plugins | 2027-01-02 |
| 📦 [`claudecode/`](collections/claudecode/) | [📄](collections/claudecode/INDEX.xml) | Agentic coding tool | 2027-01-02 |
| 📦 [`claudeplat/`](collections/claudeplat/) | [📄](collections/claudeplat/INDEX.xml) | Claude API & Managed Agents | 2027-01-02 |
| 📦 [`clerk/`](collections/clerk/) | [📄](collections/clerk/INDEX.xml) | User auth & management | 2026-12-01 |
| 📦 [`coderabbit/`](collections/coderabbit/) | [📄](collections/coderabbit/INDEX.xml) | AI code review | 2026-12-01 |
| 📦 [`convex/`](collections/convex/) | [📄](collections/convex/INDEX.xml) | All-in-one TypeScript backend | 2027-01-02 |
| 📦 [`eslint/`](collections/eslint/) | [📄](collections/eslint/INDEX.xml) | Linter (JS/TS) | 2027-01-02 |
| 📦 [`fastcheck/`](collections/fastcheck/) | [📄](collections/fastcheck/INDEX.xml) | Property-based testing (JS/TS) | 2027-01-02 |
| 📦 [`firecrawl/`](collections/firecrawl/) | [📄](collections/firecrawl/INDEX.xml) | Web scraping for AI | 2026-12-16 |
| 📦 [`grokbot/`](collections/grokbot/) | [📄](collections/grokbot/INDEX.xml) | AI agents as teammates | 2027-01-02 |
| 📦 [`grokbuild-desktop/`](collections/grokbuild-desktop/) | [📄](collections/grokbuild-desktop/INDEX.xml) | AI coding desktop app (was Cursor) | 2027-01-02 |
| 📦 [`grokbuild-tui/`](collections/grokbuild-tui/) | [📄](collections/grokbuild-tui/INDEX.xml) | AI coding terminal app | 2027-01-02 |
| 📦 [`knip/`](collections/knip/) | [📄](collections/knip/INDEX.xml) | Unused code finder (JS/TS) | 2027-01-02 |
| 📦 [`lefthook/`](collections/lefthook/) | [📄](collections/lefthook/INDEX.xml) | Git hooks manager | 2027-01-02 |
| 📦 [`marimo/`](collections/marimo/) | [📄](collections/marimo/INDEX.xml) | Reactive Python notebooks | 2026-12-01 |
| 📦 [`mcp/`](collections/mcp/) | [📄](collections/mcp/INDEX.xml) | Protocol connecting AI to tools | 2027-01-02 |
| 📦 [`nextjs/`](collections/nextjs/) | [📄](collections/nextjs/INDEX.xml) | React framework | 2026-12-20 |
| 📦 [`playwrightcli/`](collections/playwrightcli/) | [📄](collections/playwrightcli/INDEX.xml) | Browser automation CLI for agents | 2027-01-02 |
| 📦 [`prettier/`](collections/prettier/) | [📄](collections/prettier/INDEX.xml) | Opinionated code formatter | 2027-01-02 |
| 📦 [`react/`](collections/react/) | [📄](collections/react/INDEX.xml) | UI component library (JS/TS) | 2027-01-02 |
| 📦 [`rich/`](collections/rich/) | [📄](collections/rich/INDEX.xml) | Terminal formatting (Python) | 2026-12-01 |
| 📦 [`shiny/`](collections/shiny/) | [📄](collections/shiny/INDEX.xml) | Python dashboards & web apps | 2026-12-16 |
| 📦 [`tailwind/`](collections/tailwind/) | [📄](collections/tailwind/INDEX.xml) | Utility-first CSS framework | 2027-01-02 |
| 📦 [`ty/`](collections/ty/) | [📄](collections/ty/INDEX.xml) | Python type checker (Astral) | 2026-12-14 |
| 📦 [`uisdk/`](collections/uisdk/) | [📄](collections/uisdk/INDEX.xml) | Accessible UI behaviors (Vercel) | 2027-01-02 |
| 📦 [`uisdk-components/`](collections/uisdk-components/) | [📄](collections/uisdk-components/INDEX.xml) | UI SDK React components (Vercel) | 2027-01-02 |
| 📦 [`uv/`](collections/uv/) | [📄](collections/uv/INDEX.xml) | Python package manager (Astral) | 2027-01-02 |
| 📦 [`vercel/`](collections/vercel/) | [📄](collections/vercel/INDEX.xml) | Deployment platform | 2027-01-02 |
| 📦 [`vercelboard/`](collections/vercelboard/) | [📄](collections/vercelboard/INDEX.xml) | Team board for people & agents | 2027-01-02 |
| 📦 [`vitest/`](collections/vitest/) | [📄](collections/vitest/INDEX.xml) | Testing framework (JS/TS) | 2027-01-02 |
| 📦 [`zustand/`](collections/zustand/) | [📄](collections/zustand/INDEX.xml) | React state management | 2027-01-02 |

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
