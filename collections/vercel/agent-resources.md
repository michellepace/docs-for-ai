---
title: Agent Resources
description: Set up AI coding tools with Vercel documentation, reusable skills, and secure access to projects, deployments, and logs.
url: "https://vercel.com/docs/agent-resources"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "Agent Resources"
related:
  - /docs/agent-resources/integrations-for-agents
  - /docs/cli/docs
  - /docs/cli/kb
  - /docs/llms-full.txt
  - /docs/agent-resources/markdown-access
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Give AI coding tools Vercel documentation, reusable skills, and secure access to projects, deployments, and logs.

**Install the plugin**

```bash title="Terminal"
npx plugins add vercel/vercel-plugin

# In OpenCode
opencode plugin add github:vercel/vercel-plugin
```

**Install agent skills**

```bash title="Terminal"
npx skills add vercel-labs/agent-skills
```

**Connect Vercel MCP**

```bash title="Terminal"
npx -y add-mcp https://mcp.vercel.com -g
```

You can also [install AI agents and services from the Vercel Marketplace](/docs/agent-resources/integrations-for-agents) to automate workflows in your projects.

## Build with prompts

Browse the [prompt library](/kb/prompts) to build an app, extend an agent, or improve an existing project. Each prompt describes the prerequisites and expected results.

Choose a task and copy its prompt into your coding agent. Open your project in the agent and configure any required credentials separately.

## Search the docs and Knowledge Base

You and your coding agent can use the Vercel CLI to read individual pages as Markdown without logging in or linking a project.

For example, use [`vercel docs`](/docs/cli/docs) to look up the AI SDK and [`vercel kb`](/docs/cli/kb) to find a Knowledge Base guide on tracking token usage:

```bash title="Terminal"
npx vercel@latest docs search "AI SDK"
npx vercel@latest docs inspect ai-sdk

npx vercel@latest kb search "AI SDK token usage"
npx vercel@latest kb inspect ai-sdk-and-evlog
```

Your agent can pass a URL from either search to the corresponding `inspect` command.

## llms-full.txt

Use [`llms-full.txt`](/docs/llms-full.txt) to give your agent the Vercel docs in a single text file. For a question about one feature, [request an individual page as Markdown](/docs/agent-resources/markdown-access) to keep the input smaller.

### Using llms-full.txt with AI tools

You can reference the llms-full.txt file in various AI tools:

- **Claude, ChatGPT, Gemini**: Paste the URL or content into your conversation
- **Cursor, Windsurf**: Add the URL to your project's context or rules
- **Claude Code**: Use the `WebFetch` tool to fetch the content

## Markdown and agent discovery

Every documentation page is available as Markdown, and site-wide indexes help agents find pages and understand how they connect. Use the page-actions menu on any docs page to select **View as Markdown** or **Copy page**.

See [Markdown and Agent Discovery](/docs/agent-resources/markdown-access) for details on:

- Requesting any page as Markdown with the `Accept: text/markdown` header or the `.md` extension
- Using site-wide discovery indexes such as `llms.txt` and `sitemap.md`
- Searching the docs and reading pages as Markdown with the Vercel CLI
- Accessing the complete cross-link graph at [`/docs/graph.json`](/docs/graph.json)
- Exploring per-page `.graph.md` cross-link maps
- Feeding documentation to AI assistants
- [Making your own site readable by AI agents](/docs/agent-resources/markdown-access#make-your-site-readable-by-ai-agents)

## Site-wide discovery files

Agents can use these files to navigate or load the broader documentation set:

| File                                    | Use                                                    |
| --------------------------------------- | ------------------------------------------------------ |
| `https://vercel.com/llms.txt`           | A compact index of Vercel documentation                |
| `https://vercel.com/docs/llms-full.txt` | The full Vercel docs corpus in one file                |
| `https://vercel.com/docs/sitemap.md`    | A semantic page index with summaries and prerequisites |
| `https://vercel.com/docs/taxonomy.json` | Canonical product names, aliases, and deprecations     |
| `https://vercel.com/docs/graph.json`    | The complete cross-site documentation graph            |

## Vercel MCP server

The [Vercel MCP server](/docs/agent-resources/vercel-mcp) connects AI assistants directly to your Vercel account using the Model Context Protocol. This lets AI tools:

- Search Vercel documentation
- List and manage your projects
- View deployment details and logs
- Query visitors, page views, and custom events
- Check domain availability

To let agents call tools in your own application, [build an MCP server on Vercel](/docs/mcp/build).

## Coding agents

Connect terminal and editor-based coding agents such as Claude Code, OpenAI Codex, Cline, and Roo Code to AI Gateway.

See [Coding Agents](/docs/ai-gateway/coding-agents) for setup guides and configuration examples.

## Skills.sh

[Skills.sh](https://skills.sh/) is the open ecosystem for reusable AI agent capabilities. Skills are procedural knowledge packages that enhance AI coding assistants with specialized expertise.

Install skills with a single command:

```bash title="Terminal"
npx skills add <owner/repo>
```

Skills.sh supports 18+ AI agents including Claude Code, GitHub Copilot, Cursor, Cline, and many others. The directory contains skills covering:

- Framework-specific guidance (React, Vue, Next.js, and more)
- Development tools (testing, deployment, documentation)
- Specialized domains (security, infrastructure, marketing)

See [Agent Skills](/docs/agent-resources/skills) for the complete list of Vercel-provided skills, or browse the [Skills.sh directory](https://skills.sh/) to find skills from the community.

## TanStack Intent

[TanStack Intent](https://tanstack.com/intent/latest) loads agent skills from installed dependencies, keeping the guidance aligned with the package version in your project. Use it when building with libraries that publish skills, such as TanStack AI, Start, and Query.

[Set up TanStack Intent](/docs/agent-resources/skills#tanstack-intent) to choose which packages your agent can read, or [install a standalone skill](/docs/agent-resources/skills#installing-skills) for a workflow you use across projects.

## CLI workflows

End-to-end workflows that show AI agents how to compose Vercel CLI commands into complete work sessions. Each workflow covers a full task from start to finish, including the reasoning between steps.

See [CLI Workflows](/docs/agent-resources/workflows) for the full list, including:

- [Debugging production 500 errors](/docs/observability/debug-production-errors)
- [Rolling back a production deployment](/docs/deployments/rollback-production-deployment)
- [Debugging slow Vercel Functions](/docs/functions/debug-slow-functions)
- [Deploying a project from the CLI](/docs/projects/deploy-from-cli)
- [Deploying without logging in](/docs/deployments/deploy-without-logging-in)

## Generate an interface for each response

Use [generative UI](/docs/agent-resources/generative-ui) to let an agent choose how to display results. See how a follow-up question turns a deployment chart into a table.

## Build a software factory

[Software factories](/docs/agent-resources/software-factory) coordinate agents from a work request to a tested change and a draft pull request. Choose an implementation with the [AI SDK](/docs/agent-resources/software-factory/ai-sdk), [eve](/docs/agent-resources/software-factory/eve), [Mastra](/docs/agent-resources/software-factory/mastra), or [Flue](/docs/agent-resources/software-factory/flue). Combine GitHub access with Vercel model routing, sandbox execution, and review workflows.

## Build with an eve template

Deploy an eve template, then customize the agent for your use case:

## Prepare an agent for launch

If you're building an agent with eve, Mastra, or Flue, work through the [agent checklist](/docs/agent-checklist) before you launch. It covers access and security, tools and code execution, reliability and state, observability and evaluation, and cost control, with items for each framework.

To have your coding agent review your project against the checklist, copy the agent prompt at the top of that page.

## More resources

- [The complete guide to Agent Plugins](/kb/guide/agent-plugins)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)