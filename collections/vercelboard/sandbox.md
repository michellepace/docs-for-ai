---
title: Vercel Sandbox
description: Run untrusted code and AI agents in isolated Linux microVMs with Vercel Sandbox. Control network access and keep files across sessions.
url: "https://vercel.com/docs/sandbox"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "Sandbox"
related:
  - /docs/sandbox/sdk/cli
  - /docs/sandbox/examples/start-a-coding-agent
  - /docs/sandbox/quickstart
  - /docs/sandbox/pricing
  - /docs/sandbox/examples/stop-a-sandbox
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Vercel Sandbox gives you an isolated Linux microVM in the cloud, separate from your local machine. Use it to test untrusted code, run builds, or give a coding agent its own workspace.

## Try the Sandbox CLI

Open a Linux shell in a new sandbox from your terminal. With Node.js 22.19.0 or later, you can try the [Sandbox CLI](/docs/sandbox/sdk/cli) without installing it globally:

```bash title="Terminal"
npx sandbox@latest sh --rm
```

[Sign in to Vercel](/docs/sandbox/sdk/cli#authentication) if prompted. Run `pwd` in the sandbox to see your working directory. When you type `exit`, the [`--rm` flag](/docs/sandbox/sdk/cli#sandbox-sh) tells the CLI to delete the sandbox.

### Install the Sandbox CLI

Install the CLI globally to use `sandbox` or its shorthand `sbx` from any directory:

```bash title="Terminal"
npm install -g sandbox
```

You can now [open a shell](/docs/sandbox/sdk/cli#sandbox-sh) with `sandbox sh` or [start a coding agent](/docs/sandbox/examples/start-a-coding-agent). Without `--rm`, exiting the shell leaves the sandbox running. [Stop the sandbox](/docs/sandbox/sdk/cli#sandbox-stop) when you finish.

To run code from your application, follow the [TypeScript or Python quickstart](/docs/sandbox/quickstart). To estimate costs, [compare pricing and quotas](/docs/sandbox/pricing) across plans.

## Add Sandbox skills to your coding agent

Skills give a coding agent current Sandbox guidance, so it uses the right SDK and CLI commands when you ask it to work with sandboxes.

- [sandbox](https://skills.sh/vercel/sandbox/sandbox): SDK and CLI guidance for creating sandboxes, running commands, and managing files, snapshots, and network access.
- [offload-to-sandbox](https://skills.sh/vercel/vercel-plugin/offload-to-sandbox): Run heavy builds and long test suites in sandboxes and keep them off your computer.

```bash title="Terminal"
npx skills add vercel/sandbox
npx skills add https://github.com/vercel/vercel-plugin --skill offload-to-sandbox
```

Choose your coding agent when prompted. The [Vercel plugin](/docs/sandbox/quickstart) includes `offload-to-sandbox` and its own `vercel-sandbox` skill, so you don't need these if you installed the plugin.

## Active CPU pricing for agent sandboxes

When an agent waits for a model or an external API to respond, that wait time doesn't count toward [Active CPU](/docs/sandbox/pricing#active-cpu). Vercel still bills for [provisioned memory](/docs/sandbox/pricing#provisioned-memory) while the sandbox runs. [Stop the sandbox](/docs/sandbox/examples/stop-a-sandbox) when the task finishes to end compute charges.

### Example

This table shows compute charges for a sandbox with **1 vCPU and 2 GB of memory** running in `iad1` for a full day:

| Sandbox | What the meter reads | Per day | Per 30 days |
| --- | --- | --- | --- |
| Idle | 1% of a vCPU busy, 2 GB of memory in use | $1.05 | $31.45 |
| Busy all day | 1 vCPU busy, 2 GB of memory in use | $4.09 | $122.69 |
| Stopped | no CPU, no memory | $0.00 | $0.00 |

This example uses current `iad1` rates. Idle assumes 1% CPU utilization. Your utilization will vary.

The totals include CPU and [allocated memory](/docs/sandbox/pricing#provisioned-memory) only. See [pricing](/docs/sandbox/pricing) for other charges and included usage.

## Using Vercel Sandbox

Use the [JavaScript SDK](/docs/sandbox/sdk/javascript) (`@vercel/sandbox`) or the [Python SDK](/docs/sandbox/sdk/python) (`vercel-sandbox`) to create sandboxes, run commands, and manage files in your application. For interactive debugging and one-off commands, use the [Sandbox CLI](/docs/sandbox/sdk/cli).

Before running untrusted code, decide which [network destinations](/docs/sandbox/concepts/firewall) and [managed credentials](/docs/sandbox/concepts/credentials) the task needs. To reuse files across sandboxes, [mount a drive](/docs/sandbox/concepts/drives).

For a Python walkthrough, [run untrusted Python code safely with Vercel Sandbox](/kb/guide/python-and-vercel-sandbox). Execute code from a FastAPI app with network restrictions and snapshots for reusable environments.

For end-to-end examples using these interfaces, browse the [Vercel Sandbox
guides](/kb/vercel-sandbox).

[Analyze large datasets with Sandbox and MCP](/kb/guide/large-scale-data-analysis-vercel-sandbox-mcp) to run agent-generated SQL and Python while keeping the dataset outside the model's context window.

### Build a software factory with Sandbox

In a [software factory](/docs/agent-resources/software-factory), each coding agent can use its own sandbox to test a fix before opening a pull request. To try this with [Foreman](/templates/eve/eve-software-factory), follow the [eve setup guide](/docs/agent-resources/software-factory/eve).

### Search the docs and Knowledge Base from your terminal

Use [`vercel docs`](/docs/cli/docs) to read the Vercel Sandbox Python SDK reference. With [`vercel kb`](/docs/cli/kb), you can find a walkthrough for running Python code in a sandbox:

```bash title="terminal"
npx vercel@latest docs search "Sandbox Python"
npx vercel@latest docs inspect sandbox/sdk/python

npx vercel@latest kb search "Python and Vercel Sandbox"
npx vercel@latest kb inspect python-and-vercel-sandbox
```

You and your coding agent can run these Vercel CLI commands without logging in or linking a project. To read another result as Markdown, pass its URL to the corresponding `inspect` command.

## Authentication

The SDKs use [Vercel OIDC tokens](/docs/sandbox/concepts/authentication#vercel-oidc-token-recommended) by default. For local development, run `vercel link` and `vercel env pull` to get a development token. Vercel manages the token for deployed code.

Use [access tokens](/docs/sandbox/concepts/authentication#access-tokens) when OIDC is unavailable. Check [how the SDKs and CLI select a team and project](/docs/sandbox/concepts/authentication#how-the-team-and-project-are-resolved) if you can't find a sandbox.

## System specifications

Sandboxes run Linux images, with Ubuntu, Arch Linux, or any other Linux distribution you need. The default image is `vercel/sandbox/universal`, which includes the current Node.js LTS, Python 3.14, coding agents, and common utilities. You can use Vercel's [managed images](/docs/sandbox/concepts/images) or your own custom images stored in [Vercel Container Registry](/docs/container-registry).

For detailed information about the sandbox environment, see [Concepts](/docs/sandbox/concepts).

## Monitor CPU and memory usage

Use the [**Observability** tab](/d?to=%2F%5Bteam%5D%2F%5Bproject%5D%2Fobservability\&title=Go+to+Observability) in your dashboard to inspect Sandbox CPU and memory usage. From [**Sandboxes**](/d?to=%2F%5Bteam%5D%2F%5Bproject%5D%2Fsandboxes\&title=Go+to+Sandboxes), open an individual sandbox's detail page to compare its memory usage with its memory limit.

For CPU pressure, use **CPU usage**. Vercel charges for [**Active CPU**](/docs/sandbox/pricing#active-cpu), the time your code actively uses the CPU. Waiting for network requests or model calls doesn't incur CPU charges.

For memory pressure, use **Memory Usage** (`memoryUsedBytes` in the query builder). [Provisioned Memory](/docs/sandbox/pricing#provisioned-memory) measures allocated memory over time for billing. It doesn't measure how much memory your processes use.

### Monitor usage with alerts

Configure [custom monitors](/docs/alerts/configure-alerts#configure-custom-monitors) to check CPU or memory usage periodically and notify you when it exceeds a threshold you set. Create and manage monitors in [**Settings > Alerts**](/d?to=%2F%5Bteam%5D%2F%7E%2Fsettings%2Falerts). Custom monitors require a Pro or Enterprise plan with [Observability Plus](/docs/observability/observability-plus), and queries incur [data-scanned charges](/docs/observability/observability-plus#pricing).

## Features

- **[Isolation](/docs/sandbox/concepts/security#isolation-architecture)**: Each sandbox runs in a Firecracker microVM with its own kernel, filesystem, and network namespace.
- **[Managed and custom images](/docs/sandbox/concepts/images)**: Start sandboxes from Vercel's Managed Images, a shared or public image, or your own OCI images stored in [Vercel Container Registry](/docs/container-registry). Build your system packages and tooling into an image, and share it across projects and teams.
- **[System-privileged processes](/docs/sandbox/concepts/security#isolation-architecture)**: Run workloads that need system-level privileges, such as container runtimes like Docker, VPN clients, and FUSE filesystem drivers.
- **[Sessions](/docs/sandbox/concepts#how-sandboxes-work)**: Start a new session when you need compute and stop it when the task finishes.
- **[Multi-agent isolation](/docs/sandbox/concepts/multi-agent)**: Give each AI agent its own Linux user with a private home directory, and share files between agents with groups.
- **[Persistent sandboxes](/docs/sandbox/concepts/persistent-sandboxes)**: Sandboxes that auto-save state on stop and resume where you left off. Persistence is the default. No manual snapshot management needed.
- **[Lifecycle webhooks](/docs/sandbox/concepts/lifecycle-webhooks)**: Send webhooks to your backend when a sandbox session changes state.
- **[Secure Compute](/docs/sandbox/concepts/secure-compute)**: Attach sandboxes to a Secure Compute network to send their public-internet traffic through static IPs, and reach your own VPC over VPC peering.
- **[Snapshotting](/docs/sandbox/concepts/snapshots)**: Save the state of a running sandbox to resume later. Skip dependency installation on subsequent runs.
- **[Tags](/docs/sandbox/concepts/tags)**: Categorize sandboxes by environment, team, or any other criteria using key-value tags.
- **[Drives](/docs/sandbox/concepts/drives)**: Attach persistent filesystem storage to sandboxes and reuse data across sandbox runs.
- **[AI Gateway credentials](/docs/sandbox/concepts/credentials#ai-gateway-credentials)**: Call models from your code or a coding agent without supplying an API key.
- **[npm credentials](/docs/sandbox/concepts/credentials#npm-credentials)**: Install private packages from your project's or team's npm registries.
- **[Mount remote storage](/docs/sandbox/examples/mount-remote-storage)**: Mount an external object store such as Amazon S3 with a FUSE driver, and read and write remote files through the sandbox filesystem.
- **[CLI and SDKs](/docs/sandbox/sdk)**: Manage sandboxes through the CLI, JS SDK, or Python SDK. Automate sandbox workflows in your application.
- **[Ubuntu with Node.js, Python, coding agents and utilities](/docs/sandbox/concepts/images)**: By default, use Ubuntu with a large set of languages and tools available with full root access.

## Resources

[Quickstart](/docs/sandbox/quickstart): Create your first sandbox step by step.

[Examples](/docs/sandbox/examples): Task-oriented guides for common operations.

[Concepts](/docs/sandbox/concepts): Understand how sandboxes work under the hood.

[Multi-Agent Sandboxes](/docs/sandbox/concepts/multi-agent): Isolate agents with users and share files through groups.

[JS SDK Reference](/docs/sandbox/sdk/javascript): Full API documentation for JavaScript and TypeScript.

[Python SDK Reference](/docs/sandbox/sdk/python): Full API documentation for the Python Sandbox SDK.

[CLI Reference](/docs/sandbox/sdk/cli): Manage sandboxes from the command line.

[Ecosystem](/docs/sandbox/ecosystem): Use Sandbox with agent frameworks, model SDKs, and coding agents.

[Credentials](/docs/sandbox/concepts/credentials): Authenticate to private services with no setup in the sandbox.

[Pricing](/docs/sandbox/pricing): Review costs and resource limits.

[Images](/docs/sandbox/concepts/images): Start sandboxes from a Vercel Managed Image (VMI), or custom images stored in VCR.

[Container Registry](/docs/container-registry): Store custom images for Sandbox in VCR.

[Sandbox Repo](https://github.com/vercel/sandbox): View the Sandbox repository on GitHub contained the SDK and CLI codebase.

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)