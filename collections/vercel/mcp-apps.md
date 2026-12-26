---
title: MCP Apps
description: Build and deploy an MCP App with Next.js on Vercel. Test a tool and its HTML resource, then render an interactive widget in a React host with the AI SDK.
url: "https://vercel.com/docs/mcp/apps"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "MCP Apps"
related:
  - /docs/mcp/webmcp
  - /docs/mcp/build
  - /docs/cli/deploy
  - /docs/deployment-protection
  - /docs/mcp/agents/ai-sdk
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

[MCP Apps](https://modelcontextprotocol.io/docs/extensions/apps) let a Model Context Protocol (MCP) server display an interactive result inside a conversation. For example, a greeting card can let someone switch languages without sending another prompt. To give a browser agent access to controls on your existing website, use [WebMCP](/docs/mcp/webmcp) instead.

## How an MCP App works

The [MCP Apps Next.js Starter](/templates/next.js/mcp-apps-next-js-starter) serves both the MCP endpoint and the widget in one Vercel project:

| Part     | What it does                                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------- |
| Tool     | `greet` returns text and structured data. Its `_meta.ui.resourceUri` points to a `ui://` resource.                           |
| Resource | The server returns the HTML for `app/page.tsx` with the MIME type `text/html;profile=mcp-app`.                               |
| Host     | The chat application loads the resource in a sandboxed iframe and sends the tool result to the widget.                       |
| Widget   | The greeting card uses `app.callServerTool()` to call `translate_greeting` through the host when someone selects a language. |

The starter uses the `App` class from `@modelcontextprotocol/ext-apps` to exchange messages with the host. Keep a text result like the greeting for clients that don't display the card.

## 1. Run the starter locally

Use Node.js 22 or later, Git, and pnpm. Clone the [starter repository](https://github.com/vercel-labs/mcp-apps-nextjs-starter) and start Next.js:

```bash title="Terminal"
git clone https://github.com/vercel-labs/mcp-apps-nextjs-starter.git
cd mcp-apps-nextjs-starter
pnpm install
pnpm dev
```

The starter serves MCP at `/mcp`, not `/api/mcp`. Opening `/` directly shows the widget without a host to supply the greeting.

## 2. Test the tool and its UI resource

In another terminal, run the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) against the local server. Replace `3000` if Next.js uses a different port:

```bash title="Terminal"
npx @modelcontextprotocol/inspector@latest --cli http://localhost:3000/mcp --transport http --method tools/list
npx @modelcontextprotocol/inspector@latest --cli http://localhost:3000/mcp --transport http --method tools/call --tool-name greet --tool-arg name=Ada
```

Check for `Hello, Ada!` in the result. Inspector lists both tools. The `translate_greeting` tool declares `visibility: ["app"]`, so a host that respects this setting keeps it out of the model's tool list.

Read the URI from `greet`'s `_meta.ui.resourceUri`. For the starter's default widget, run:

```bash title="Terminal"
npx @modelcontextprotocol/inspector@latest --cli http://localhost:3000/mcp --transport http --method resources/read --uri ui://mcp-apps-nextjs-starter/widget-v1.html
```

The response should contain HTML with the `text/html;profile=mcp-app` MIME type. Inspector verifies the resource. To test the interaction, open the app in a host that supports MCP Apps.

## 3. Deploy to Vercel and test the widget

> **Warning:**
>
> The first deployment of a new project goes to production. The starter uses public greeting tools. [Require authorization](/docs/mcp/build#enabling-authorization) before adding tools that access private data or change state.

Run the [Vercel CLI](/docs/cli/deploy) from the project root:

```bash title="Terminal"
vercel deploy
```

1. [Connect a compatible host](/docs/mcp/build#configure-an-mcp-host) such as Claude or ChatGPT to your deployment URL with `/mcp` appended.
2. Ask the host to **Greet Ada**. Check that the greeting card appears in the conversation.
3. In a host that supports tool calls from the widget, select **Español**. The card should show **¡Hola, Ada!**

If the host shows only text, check that it supports MCP Apps and can reach both the endpoint and the widget assets. [Deployment Protection](/docs/deployment-protection) can block a remote host even when you can open the preview in your browser.

## Render MCP Apps with the AI SDK

To host the greeting card, start with a React chat that uses `useChat` from `@ai-sdk/react` and a server route that streams responses with `streamText` from `ai`. Use the [AI SDK's MCP Apps helpers](https://ai-sdk.dev/docs/ai-sdk-core/mcp-apps) from `@ai-sdk/mcp` on the server.

Treat widget HTML as untrusted. Before advertising MCP Apps support, serve the [example sandbox proxy](https://github.com/vercel/ai/blob/main/examples/ai-e2e-next/app/chat/mcp-apps/sandbox/route.ts) on a separate origin. The renderer waits for the proxy's `ui/notifications/sandbox-proxy-ready` message before sending the HTML for the inner iframe.

1. [Connect to the starter's `/mcp` endpoint](/docs/mcp/agents/ai-sdk) in your chat route. Pass `capabilities: mcpAppClientCapabilities` to `createMCPClient`.
2. Get `modelVisible` from `splitMCPAppTools(await client.listTools())` and pass `client.toolsFromDefinitions(modelVisible)` as `tools` to `streamText`. The model sees `greet` but doesn't see the app-only `translate_greeting` tool.
3. Close the chat route's MCP client when the stream ends or if the route fails at any point.
4. Pass each tool part to [`MCPAppRenderer`](https://ai-sdk.dev/docs/reference/ai-sdk-ui/mcp-app-renderer) in your React chat. Set `sandbox.url` to the proxy URL and `sandbox.targetOrigin` to its origin. Use `fallback` to show text for tools without a widget.

Widget requests can arrive after the chat stream ends. Adapt the [example host route](https://github.com/vercel/ai/blob/main/examples/ai-e2e-next/app/chat/mcp-apps/host/route.ts) to connect to the starter's `/mcp` endpoint. For each widget request, authenticate the caller and create a new MCP client. If the MCP server requires authorization, use an access token scoped to the caller. Close the client in `finally`.

Have each renderer callback send a `POST` request to the host route with these JSON fields and return the result to the renderer:

| Callback                    | `method`                 | `params`                                                        |
| --------------------------- | ------------------------ | --------------------------------------------------------------- |
| `loadResource(app)`         | `mcp-apps/read-resource` | `{ uri: app.resourceUri }`                                      |
| `handlers.callTool(params)` | `tools/call`             | The callback's `params` object with the tool name and arguments |

For resource requests, check the caller's access to the resource. Call `readMCPAppResource({ client, uri })` to validate the `ui://` URI and MIME type before returning the HTML and rendering metadata.

For each tool request, get `appVisible` from `splitMCPAppTools(await client.listTools())` on the server. Check the name against `appVisible.tools`, validate the arguments, and verify the caller's permission. Reject the request if any check fails. Otherwise, return the result of `client.callTool` with the validated name and arguments.

To test the host, ask it to greet Ada, then select **Español** on the card. The card should show **¡Hola, Ada!** without another model call.

## Next steps

- [Connect the AI SDK to an MCP server](/docs/mcp/agents/ai-sdk)
- [Show a live Vercel Sandbox desktop in a conversation](/docs/sandbox/examples/desktop-streaming#stream-the-desktop-into-claude-chatgpt-and-other-apps)
- [Monitor tool calls on Vercel](/docs/observability/mcp)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)