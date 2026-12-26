---
title: WebMCP
description: Use WebMCP and UI SDK to let a browser agent read and edit a field in a React app. Limit which actions it can take and test the page on Vercel.
url: "https://vercel.com/docs/mcp/webmcp"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "WebMCP"
related:
  - /docs/mcp/apps
  - /docs/mcp/build
  - /docs/frameworks/frontend/vite
  - /docs/mcp/agents
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

WebMCP lets a website register tools that a browser agent can use while the page is open. With [UI SDK](https://ui-sdk.dev/docs/agents/connect-an-agent/webmcp), an agent can find a field by its label and change the value through the component's API.

You don't need a remote MCP endpoint for this example. To show a widget inside a chat conversation, use [MCP Apps](/docs/mcp/apps). To make tools available without an open page, [build an MCP server](/docs/mcp/build).

## Prerequisites

Start with a React 19 project that uses [Vite](/docs/frameworks/frontend/vite). To test the agent interaction, use a browser that supports `document.modelContext.registerTool` and a browser agent with access to site tools.

## 1. Install UI SDK

UI SDK is in beta. Install matching versions of the React and core packages in your project root:

**pnpm**

```bash title="Terminal"
pnpm add --save-exact @ui-sdk/react@0.1.0-beta.25 @ui-sdk/core@0.1.0-beta.25
```

**yarn**

```bash title="Terminal"
yarn add --exact @ui-sdk/react@0.1.0-beta.25 @ui-sdk/core@0.1.0-beta.25
```

**npm**

```bash title="Terminal"
npm install --save-exact @ui-sdk/react@0.1.0-beta.25 @ui-sdk/core@0.1.0-beta.25
```

**bun**

```bash title="Terminal"
bun add --exact @ui-sdk/react@0.1.0-beta.25 @ui-sdk/core@0.1.0-beta.25
```

## 2. Register tools in the browser

Replace `src/App.tsx` with the example below. `createAgent()` connects UI SDK components to a bridge. `registerTools()` makes the bridge available to the browser agent and returns a cleanup function that React calls when the component unmounts:

```tsx title="src/App.tsx"
import { useEffect } from 'react'
import { createAgent, registerTools } from '@ui-sdk/react/agent'
import { Input } from '@ui-sdk/react/input'

export default function App() {
  useEffect(() => {
    const agent = createAgent()

    return registerTools(agent, {
      allow: (step) =>
        !step.confirm &&
        step.component === 'input' &&
        step.label === 'Project name' &&
        step.action === 'setValue',
    })
  }, [])

  return (
    <label>
      Project name
      <Input aria-label="Project name" defaultValue="Apollo" />
    </label>
  )
}
```

```jsx title="src/App.jsx"
import { useEffect } from 'react'
import { createAgent, registerTools } from '@ui-sdk/react/agent'
import { Input } from '@ui-sdk/react/input'

export default function App() {
  useEffect(() => {
    const agent = createAgent()

    return registerTools(agent, {
      allow: (step) =>
        !step.confirm &&
        step.component === 'input' &&
        step.label === 'Project name' &&
        step.action === 'setValue',
    })
  }, [])

  return (
    <label>
      Project name
      <Input aria-label="Project name" defaultValue="Apollo" />
    </label>
  )
}
```

The bridge exposes three tools:

| Tool       | What the agent can do                                            |
| ---------- | ---------------------------------------------------------------- |
| `snapshot` | Read the current state of visible UI SDK components.             |
| `query`    | Find components that match a search, such as `Project name`.     |
| `act`      | Request actions on a component, such as setting a field's value. |

The `allow` callback accepts only `setValue` on an input labeled **Project name** and refuses steps that require confirmation. Keep the label unique. This example changes the value on the page without saving it to a server.

> **Note:**
>
> `allow` restricts actions, not what the agent can read. Use [UI SDK permissions](https://ui-sdk.dev/docs/agents/connect-an-agent/permissions) to hide sensitive controls or redact values. Keep authorization checks for saved changes on your server.

## 3. Test the interaction

Start Vite from your project root:

```bash title="Terminal"
npx vite
```

Open the local URL in the browser that runs your agent. In the browser console, check for the registration API:

```js title="Browser console"
typeof document.modelContext?.registerTool
```

If the result is `"undefined"`, UI SDK skips registration and the input still works manually. If the result is `"function"`, give the browser agent these instructions one at a time:

1. **Use snapshot to read Project name.** Check that the agent reports `Apollo`.
2. **Use act to set Project name to Atlas.** Check that the field changes to `Atlas`.
3. **Use act to call clear on Project name.** The bridge should refuse `clear` and leave `Atlas` in the field.

If the tools don't appear, check the browser agent's site permissions and open the page directly. The [UI SDK walkthrough](https://ui-sdk.dev/docs/agents/connect-an-agent/guide) includes steps for testing in ChatGPT's built-in browser.

## 4. Verify the page on Vercel

[Deploy your Vite project](/docs/frameworks/frontend/vite) to Vercel. Open the deployment URL in the same browser and repeat the checks. WebMCP tools belong to the open document, so give the agent the page URL without appending `/mcp`.

## Next steps

- [Show an interactive tool result with MCP Apps](/docs/mcp/apps)
- [Connect an agent to a remote MCP server](/docs/mcp/agents)
- [Learn how WebMCP differs from a backend MCP server](/blog/making-the-web-agent-native-with-webmcp)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)