---
title: Connect an Agent to an MCP Server
description: Connect eve, AI SDK, Chat SDK, TanStack AI, Mastra, or Flue to a Model Context Protocol (MCP) server on Vercel to discover and call tools.
url: "https://vercel.com/docs/mcp/agents"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "Connect an Agent"
related:
  - /docs/mcp
  - /docs/mcp/agents/eve
  - /docs/mcp/agents/ai-sdk
  - /docs/mcp/agents/chat-sdk
  - /docs/mcp/agents/tanstack-ai
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Connect your application or agent to a [Model Context Protocol (MCP)](/docs/mcp) server to use its tools. Choose the guide for your agent framework:

| Framework                                   | Use it when                                                    | Connection setup                                                             |
| ------------------------------------------- | -------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| [eve](/docs/mcp/agents/eve)                 | You build durable backend agents with eve.                     | Define a connection under `agent/connections/` and configure authentication. |
| [AI SDK](/docs/mcp/agents/ai-sdk)           | You build agents and model calls with the AI SDK.              | Create an MCP client and pass its tools to the model.                        |
| [Chat SDK](/docs/mcp/agents/chat-sdk)       | You want a Slack bot to call MCP tools.                        | Handle mentions with Chat SDK and pass the tools to an AI SDK agent.         |
| [TanStack AI](/docs/mcp/agents/tanstack-ai) | You use TanStack AI's chat and streaming APIs.                 | Pass an MCP client to `chat()` for managed tool discovery and cleanup.       |
| [Mastra](/docs/mcp/agents/mastra)           | You want to choose which remote tools a Mastra agent can call. | Discover tools with `MCPClient` and pass the ones you need to `Agent`.       |
| [Flue](/docs/mcp/agents/flue)               | You want Flue to manage the connection for your agent.         | Declare the server and allowed tools with `useMcpConnection()`.              |

The eve example connects to Linear through [Vercel Connect](/docs/connect). The other examples use a [server that exposes `roll_dice`](/docs/mcp/build#deploy-an-mcp-server-on-vercel) and send model requests through [AI Gateway](/docs/ai-gateway).

## Connect to a server

Give your agent the MCP server's endpoint and any credentials the server requires. Model credentials and MCP credentials authenticate separate requests.

For OAuth-protected servers, see the Vercel Connect guides for [eve](/docs/connect/frameworks/eve#authorize-an-mcp-connection), [AI SDK](/docs/connect/frameworks/ai-sdk-and-mcp), and [TanStack AI](/docs/connect/frameworks/tanstack-ai).

## More resources

- [Deploy an MCP server on Vercel](/docs/mcp/build) to expose your application's tools.
- [Use Vercel's MCP server](/docs/agent-resources/vercel-mcp) to work with Vercel projects, deployments, and documentation.

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)