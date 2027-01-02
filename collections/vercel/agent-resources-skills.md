---
title: Agent Skills
description: Create and share agent skills with SKILL.md, install standalone skills with the skills CLI, or use pnpm or TanStack Intent to load skills from dependencies.
url: "https://vercel.com/docs/agent-resources/skills"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "Skills"
related:
  - /docs/frameworks/agents/eve
  - /docs/agent-runs
  - /docs/agent-resources/vercel-plugin
  - /docs/sandbox/quickstart
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Agent skills package reusable instructions for a task in a `SKILL.md` file. An agent can use the skill's name and description to decide when to load the full instructions. For example, a review skill can tell an agent which checks to run before it recommends merging a pull request.

## Installing skills

Review the instructions and any scripts before installing a skill. From your project directory, list the skills in a repository:

```bash title="Terminal"
npx skills add vercel-labs/agent-skills --list
```

Use `--skill` to install a skill by name, such as Vercel's React best practices:

```bash title="Terminal"
npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices
```

Follow the prompts to select your agent and installation scope. Use project scope to share the skill in the repository or global scope to use it across projects. To check which skills you installed in the project, run:

```bash title="Terminal"
npx skills list
```

## Create and share a skill

Create a directory under `skills/` in your Git repository. In `skills/review-docs/SKILL.md`, set `name` to match the directory and write a `description` that tells the agent when to use the skill:

```md title="skills/review-docs/SKILL.md"
---
name: review-docs
description: Check internal links when reviewing changes to documentation pages.
---

For each new internal link, find the target page and check that the heading exists.
Report broken links with the source file and the missing destination.
```

Keep the instructions in the Markdown body. The [Agent Skills specification](https://agentskills.io/specification) also defines optional directories for scripts and reference files.

Commit the skill directory and push it to a repository your teammates can read. Share this command with them, replacing `your-org/your-repo` with the repository owner and name:

```bash title="Terminal"
npx skills add your-org/your-repo --skill review-docs
```

## Add skills to an eve agent

Place a Markdown file in `agent/skills/` or install a published skill from the root of your [eve project](/docs/frameworks/agents/eve#create-an-agent). By default, eve lists each skill's name and description in the prompt. The model calls `eve__skill` to load the instructions when a request matches. To give the agent a new action, such as querying a database, [add a tool](/docs/frameworks/agents/eve#add-tools-to-an-eve-agent).

### Write an eve skill

For example, create `agent/skills/review-plan.md` to check project plans before a team starts work:

```md title="agent/skills/review-plan.md"
---
description: Review a project plan for missing owners and deadlines.
---

List each task that lacks an owner or a deadline. Ask for the missing
information before proposing a schedule.
```

The filename gives the skill its name, `review-plan`. If you omit `description` in a single Markdown file, eve uses the first nonempty line of the body that isn't a code fence marker.

For a skill with supporting files, use `agent/skills/review-plan/SKILL.md` instead. This format requires a `description`. Put a checklist in `references/checklist.md` next to `SKILL.md` and tell the agent when to read it. Reading supporting files requires a sandbox.

### Install a published skill in eve

Review the skill's source, then run the skills CLI from your eve project:

```bash title="Terminal"
npx skills add vercel-labs/agent-skills
```

The CLI shows a confirmation prompt:

```text title="Terminal"
Detected an eve project. Install skills for eve?
● Yes / ○ No
```

Select **Yes** to install the skills into your project's `agent/skills/` directory. Select **No** to install them for your local AI coding agent.

### Load different skills for each caller

For a team-specific playbook, create `agent/skills/playbook.ts` and import [`defineSkill`](https://eve.dev/docs/skills) and [`defineDynamic`](https://eve.dev/docs/guides/dynamic-capabilities#dynamic-skills) from `eve/skills`. Export the result of `defineDynamic` as the default. In its callback, use `ctx.session.auth.current` to look up the playbook the caller can access. Return `defineSkill({ description, content })` with the Markdown body in `content`, or `null` if no playbook applies.

eve runs the callback before each ordinary model call. Use `ctx.memo` with a caller-specific key for lookups you can reuse. Test with one caller who has a playbook and another who doesn't. Only the first should have the `playbook` skill.

### Verify an eve skill loads

To test the `review-plan` example, start a new session and ask `Review this project plan: Write the migration guide by Friday.` Check for a `review-plan` skill load and a question about the missing owner. If the agent skips the skill, ask for it by name to check discovery, then revise the description to match the original request. For a deployed agent, inspect skill loads in [Agent Runs](/docs/agent-runs).

## React and Next.js

Skills for building performant React and Next.js applications.

On Next.js 16.3 and later, `next dev` sets up version-matched framework guidance for agents through the bundled docs and `AGENTS.md`. The skills below add specific workflows on top of it. Learn more in [How Next.js supports AI coding agents](https://nextjs.org/docs/app/guides/ai-agents).

| Skill                                                                                                 | Description                                                                                                  | Install                                                                       |
| ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| [vercel-react-best-practices](https://skills.sh/vercel-labs/agent-skills/vercel-react-best-practices) | React and Next.js performance optimization guidelines with 40+ rules across 8 categories                     | `npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices` |
| [vercel-composition-patterns](https://skills.sh/vercel-labs/agent-skills/vercel-composition-patterns) | React composition patterns that scale, helping avoid boolean prop proliferation                              | `npx skills add vercel-labs/agent-skills --skill vercel-composition-patterns` |
| [vercel-react-native-skills](https://skills.sh/vercel-labs/agent-skills/vercel-react-native-skills)   | React Native best practices with 16 rules covering performance, architecture, and platform-specific patterns | `npx skills add vercel-labs/agent-skills --skill vercel-react-native-skills`  |
| [next-dev-loop](https://skills.sh/vercel/next.js/next-dev-loop)                                       | Verify that Next.js code changes work in a running dev server, using Next.js MCP and browser checks          | `npx skills add vercel/next.js --skill next-dev-loop`                         |
| [next-cache-components-adoption](https://skills.sh/vercel/next.js/next-cache-components-adoption)     | Turn on Cache Components in a Next.js app and resolve the blocking routes it surfaces                        | `npx skills add vercel/next.js --skill next-cache-components-adoption`        |
| [next-cache-components-optimizer](https://skills.sh/vercel/next.js/next-cache-components-optimizer)   | Grow the static shell of Next.js routes so pages and navigations render instantly                            | `npx skills add vercel/next.js --skill next-cache-components-optimizer`       |
| [cra-to-next-migration](https://skills.sh/vercel-labs/migration-skills/cra-to-next-migration)         | Comprehensive guide for converting Create React App projects to Next.js                                      | `npx skills add vercel-labs/migration-skills --skill cra-to-next-migration`   |
| [turborepo](https://skills.sh/vercel/turborepo/turborepo)                                             | Build system guide for JavaScript and TypeScript monorepos with task caching and parallel execution          | `npx skills add vercel/turborepo`                                             |

## AI SDK

Skills for building AI-powered applications with the Vercel AI SDK.

| Skill                                                           | Description                                                                                                      | Install                                                 |
| --------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| [ai-sdk](https://skills.sh/vercel/ai/ai-sdk)                    | Answer questions about the AI SDK and help build AI-powered features including agents, chatbots, and RAG systems | `npx skills add vercel/ai --skill ai-sdk`               |
| [ai-elements](https://skills.sh/vercel/ai-elements/ai-elements) | Component library built on shadcn/ui for AI-native applications                                                  | `npx skills add vercel/ai-elements --skill ai-elements` |
| [streamdown](https://skills.sh/vercel/streamdown/streamdown)    | Streaming-optimized React Markdown renderer with built-in security                                               | `npx skills add vercel/streamdown --skill streamdown`   |

## Sandbox

Use these skills to run code in an isolated Linux environment or move heavy builds and tests off your local machine.

| Skill                                                                           | Description                                                                                                    | Install                                                          |
| ------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| [sandbox](https://skills.sh/vercel/sandbox/sandbox)                             | Create sandboxes, execute code, manage files, and run development servers with the Sandbox SDK and CLI         | `npx skills add vercel/sandbox --skill sandbox`                  |
| [offload-to-sandbox](https://skills.sh/vercel/vercel-plugin/offload-to-sandbox) | Run heavy builds, test suites, and parallel experiments in Vercel Sandboxes, then collect results and clean up | `npx skills add vercel/vercel-plugin --skill offload-to-sandbox` |

The [Vercel plugin](/docs/agent-resources/vercel-plugin) also bundles Sandbox guidance as `vercel-sandbox`, alongside `offload-to-sandbox`. Follow the [Sandbox quickstart](/docs/sandbox/quickstart) to connect your Vercel project and run your first command.

## Design and UI

Skills for building accessible, performant user interfaces.

| Skill                                                                                     | Description                                                                                                        | Install                                                                 |
| ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------- |
| [web-design-guidelines](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines) | Review UI code for Web Interface Guidelines compliance with 100+ rules covering accessibility, performance, and UX | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| [building-components](https://skills.sh/vercel/components.build/building-components)      | Guidance on building UI components with accessibility, composable APIs, and theming                                | `npx skills add vercel/components.build --skill building-components`    |

## Browser automation

Compare [browser automation tools for AI agents](/i/browser-automation-tools).

| Skill                                                                      | Description                                                                                               | Install                                    |
| -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------ |
| [agent-browser](https://skills.sh/vercel-labs/agent-browser/agent-browser) | Browser automation CLI for AI agents including navigation, form filling, screenshots, and data extraction | `npx skills add vercel-labs/agent-browser` |

## Deployment

Skills for deploying applications to Vercel.

| Skill                                                                           | Description                                                                                             | Install                                                            |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| [deploy-to-vercel](https://skills.sh/vercel-labs/agent-skills/deploy-to-vercel) | Deploy applications to Vercel with git push or the CLI, or as a temporary deployment when not logged in | `npx skills add vercel-labs/agent-skills --skill deploy-to-vercel` |
| [vercel-cli](https://skills.sh/vercel/vercel/vercel-cli)                        | Deploy, manage, and develop projects on Vercel from the command line                                    | `npx skills add vercel/vercel --skill vercel-cli`                  |
| [autoship](https://skills.sh/vercel-labs/autoship/autoship)                     | Automated releases with repository cloning, AI-powered changeset generation, and npm publishing         | `npx skills add vercel-labs/autoship --skill autoship`             |

## Commerce

Skills for building commerce and payment experiences.

| Skill                                                            | Description                                                                          | Install                                                          |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------------------------- |
| [ucp](https://skills.sh/vercel-labs/agentic-commerce-skills/ucp) | Universal Commerce Protocol for checkout sessions, payments, and commerce operations | `npx skills add vercel-labs/agentic-commerce-skills --skill ucp` |

## Workflow

Skills for building durable, resilient workflows.

| Skill                                                  | Description                                                                      | Install                                           |
| ------------------------------------------------------ | -------------------------------------------------------------------------------- | ------------------------------------------------- |
| [workflow](https://skills.sh/vercel/workflow/workflow) | Durable, resilient async functions with retry logic and step-based orchestration | `npx skills add vercel/workflow --skill workflow` |

## JSON Render

Skills for the [JSON Render](https://github.com/vercel-labs/json-render) generative UI framework.

| Skill                                                                                          | Description                                                                    | Install                                                                   |
| ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------- |
| [json-render-core](https://skills.sh/vercel-labs/json-render/json-render-core)                 | Core package for schema definition, catalog creation, and spec streaming       | `npx skills add vercel-labs/json-render --skill json-render-core`         |
| [json-render-react](https://skills.sh/vercel-labs/json-render/json-render-react)               | React renderer that converts JSON specs into React component trees             | `npx skills add vercel-labs/json-render --skill json-render-react`        |
| [json-render-react-native](https://skills.sh/vercel-labs/json-render/json-render-react-native) | React Native renderer for JSON specs with standard components and data binding | `npx skills add vercel-labs/json-render --skill json-render-react-native` |
| [json-render-remotion](https://skills.sh/vercel-labs/json-render/json-render-remotion)         | Remotion renderer that turns JSON timeline specs into videos                   | `npx skills add vercel-labs/json-render --skill json-render-remotion`     |
| [remotion-best-practices](https://skills.sh/vercel-labs/json-render/remotion-best-practices)   | Best practices for Remotion video creation in React with 30+ rule files        | `npx skills add vercel-labs/json-render --skill remotion-best-practices`  |

## Utility

General-purpose skills for agent workflows.

| Skill                                                                               | Description                                                               | Install                                                                |
| ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| [find-skills](https://skills.sh/vercel-labs/skills/find-skills)                     | Discover and install agent skills from the skills.sh directory            | `npx skills add vercel-labs/skills --skill find-skills`                |
| [before-and-after](https://skills.sh/vercel-labs/before-and-after/before-and-after) | Screenshot comparison tool for capturing before/after states of web pages | `npx skills add vercel-labs/before-and-after --skill before-and-after` |

## Finding more skills

Browse the [skills.sh directory](https://skills.sh/) to discover skills from Vercel and the community. You can also search for skills using the CLI:

```bash title="Terminal"
npx skills find react
```

## TanStack Intent

[TanStack Intent](https://tanstack.com/intent/latest) loads agent skills from installed dependencies that ship them, such as TanStack AI, Start, and Query. You can use it in npm projects with any framework.

Use the [skills CLI](#installing-skills) for guidance you want to install independently, such as a team's review checklist. Use Intent when the instructions depend on a library's API. Updating the dependency also updates the skills it ships.

### Load skills from installed dependencies

In a project with dependencies that ship skills, run the setup command in an interactive terminal:

```bash title="Terminal"
npx @tanstack/intent@latest install
```

On first use, choose the packages or individual skills your agent can use. Selecting a package includes future skills in that package. Review the selection before you confirm it. Intent saves the rules in `package.json` under `intent.skills` and adds loading instructions to your agent's configuration file.

List the available skills, then load one using its `package#skill` identifier. For a project with TanStack AI installed and enabled, run:

```bash title="Terminal"
npx @tanstack/intent@latest list
npx @tanstack/intent@latest load '@tanstack/ai#ai-core'
```

The `load` command prints the selected skill's content for your installed package version. To load a different skill, replace `@tanstack/ai#ai-core` with an identifier from the `list` output.

To verify that your agent uses the skill, start a new session and ask the agent to add a tool to a TanStack AI chat. Check the agent's tool history for a matching `load` command before the first edit, then compare the changes with the skill's instructions.

If `list` returns no skills, check that the installed version includes a `skills/` directory. Review `intent.skills` and `intent.exclude` in your project's `package.json`. Exclusions take precedence, even when you allow the whole package. See the [TanStack Intent consumer quickstart](https://tanstack.com/intent/latest/docs/getting-started/quick-start-consumers) for workspace permissions.

### Ship skills with an npm package

Keep each `SKILL.md` in the package that owns the API. For example, a client library can ship retry guidance in `skills/retries/SKILL.md` alongside the code it describes.

Follow the [TanStack Intent maintainer quickstart](https://tanstack.com/intent/latest/docs/getting-started/quick-start-maintainers) to set up the repository and register your skills. After editing the guidance, sync the package metadata and run the checks. If you have pending reviews, use the interactive command between those steps to record your decisions in a terminal outside CI:

```bash title="Terminal"
npx @tanstack/intent@latest maintainer sync
npx @tanstack/intent@latest maintainer review --interactive
npx @tanstack/intent@latest maintainer check
```

Resolve any issues the check reports. Before you release the library, inspect the package archive to confirm it includes the skill. Install the package in a test project and use `list` and `load` to verify that a consumer can read the instructions.

## Link skills from dependencies with pnpm

With [pnpm 12.11.0 or later](https://pnpm.io/agent-skills), you can use skills from your project's direct dependencies without installing a separate CLI. When you run `pnpm install`, pnpm lists packages with skills that need your approval. The install completes without linking those skills.

Review each skill's `SKILL.md` and any scripts it includes. From your project directory, run the following command and select the packages you trust:

```bash title="Terminal"
pnpm approve
```

pnpm records your choices under `permissions` in `pnpm-workspace.yaml`. Setting `skills: true` for a package approves all its skills, including any it adds in future versions.

By default, pnpm links approved skills into existing agent directories at the workspace root, such as `.agents/skills` or `.claude/skills`. Check your agent's directory for a link to the skill in `node_modules`. If pnpm can't find a directory to link into, set `skills.dirs` in `pnpm-workspace.yaml` and run `pnpm install` again.

If you maintain a package, include each skill in its own directory, such as `skills/retries/SKILL.md`. Match the directory name to the `name` in the skill's frontmatter and check that the published package includes the directory.

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)