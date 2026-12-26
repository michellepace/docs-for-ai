---
title: Build an MCP Server with Next.js
description: Build an MCP server in the Next.js App Router on Vercel. Serve tools over Streamable HTTP with mcp-handler and protect the route with OAuth.
url: "https://vercel.com/docs/mcp/build/nextjs"
docs_index: /llms.txt
lastUpdated: 2026-12-16
navTitle: "Next.js"
related:
  - /docs/mcp
  - /docs/frameworks/full-stack/nextjs
  - /docs/cli
  - /docs/mcp/build
  - /docs/cli/deploy
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

In the Next.js App Router, use `mcp-handler` to turn a [Route Handler](https://nextjs.org/docs/app/getting-started/route-handlers) into a [Model Context Protocol (MCP)](/docs/mcp) endpoint on Vercel. Start with a public `roll_dice` tool at `/api/mcp`, test it over Streamable HTTP, then add OAuth before you expose private tools.

## Can I add an MCP server to an existing Next.js app?

Yes. Vercel deploys the MCP route alongside your pages. Put it in `app/api/mcp/`, or `src/app/api/mcp/` if you use a `src` directory. MCP clients send tool calls with `POST`, so you can't use a [static export](https://nextjs.org/docs/app/guides/static-exports), which only supports `GET` Route Handlers.

## Prerequisites

Start with a [Next.js](/docs/frameworks/full-stack/nextjs) App Router project, Node.js 22 or later, and the [Vercel CLI](/docs/cli).

## 1. Install the packages

Install `mcp-handler` v2, the MCP server SDK v2, and Zod v4:

**pnpm**

```bash title="Terminal"
pnpm i mcp-handler@2 @modelcontextprotocol/server@2 zod@4
```

**yarn**

```bash title="Terminal"
yarn add mcp-handler@2 @modelcontextprotocol/server@2 zod@4
```

**npm**

```bash title="Terminal"
npm i mcp-handler@2 @modelcontextprotocol/server@2 zod@4
```

**bun**

```bash title="Terminal"
bun add mcp-handler@2 @modelcontextprotocol/server@2 zod@4
```

> **Note:**
>
> Version 2 of `mcp-handler` uses `@modelcontextprotocol/server`
> instead of `@modelcontextprotocol/sdk` and changes tool registration.
> Follow the [migration guide](https://github.com/vercel-labs/mcp-handler#migrating-from-1x) to update an
> existing server.

## 2. Define the tool

Create `app/api/mcp/route.ts`. Next.js routes requests to `/api/mcp` based on the file location, so `mcp-handler` needs no base path:

**TypeScript**

```ts title="app/api/mcp/route.ts"
import { createMcpHandler } from 'mcp-handler';
import { z } from 'zod';

const handler = createMcpHandler((server) => {
  server.registerTool(
    'roll_dice',
    {
      description: 'Roll an N-sided die',
      inputSchema: z.object({ sides: z.number().int().min(2) }),
    },
    async ({ sides }) => {
      const value = 1 + Math.floor(Math.random() * sides);
      return {
        content: [{ type: 'text', text: `🎲 You rolled a ${value}!` }],
      };
    },
  );
});

export { handler as GET, handler as POST };
```

**JavaScript**

```js title="app/api/mcp/route.js"
import { createMcpHandler } from 'mcp-handler';
import { z } from 'zod';

const handler = createMcpHandler((server) => {
  server.registerTool(
    'roll_dice',
    {
      description: 'Roll an N-sided die',
      inputSchema: z.object({ sides: z.number().int().min(2) }),
    },
    async ({ sides }) => {
      const value = 1 + Math.floor(Math.random() * sides);
      return {
        content: [{ type: 'text', text: `🎲 You rolled a ${value}!` }],
      };
    },
  );
});

export { handler as GET, handler as POST };
```

## 3. Test the tool locally

Start your Next.js development server:

```bash title="Terminal"
npx next dev
```

In another terminal, use the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) to call `roll_dice`. Replace `3000` if your development server uses a different port:

```bash title="Terminal"
npx @modelcontextprotocol/inspector@latest --cli http://localhost:3000/api/mcp --transport http --method tools/call --tool-name roll_dice --tool-arg sides=6
```

The result shows a number between one and six. Try `sides=1` to check that the tool rejects invalid input.

## 4. Deploy to Vercel

> **Warning:**
>
> The first deployment of a new project goes to production. This example accepts
> calls without authentication. [Require authorization](/docs/mcp/build#enabling-authorization)
> before exposing private data or actions.

Run the [Vercel CLI](/docs/cli/deploy) from your project root:

```bash title="Terminal"
vercel deploy
```

## 5. Verify the deployment

Append `/api/mcp` to the deployment URL and run the Inspector command again with that URL in place of `http://localhost:3000/api/mcp`. Check that `roll_dice` returns a valid roll. If [Deployment Protection](/docs/deployment-protection) blocks the request, [configure automation access](/docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation) for your client.

## Do I need Redis for an MCP server on Vercel?

No. With `mcp-handler` v2, the Next.js route handles each Streamable HTTP request independently. You don't need a Redis connection or a separate `/sse` route for the transport. If a tool needs to remember data between calls, store that data in your application's own database.

## Secure your server with OAuth

Wrap your MCP handler with `withMcpAuth` and set `required: true` to require a valid token. Return the verified client's identity and scopes from `verifyToken`.

The following example uses a token from the `MCP_DEMO_TOKEN` environment variable for local testing. Set that variable in `.env.local` before starting your development server. For production, replace the comparison with your authorization server's token verification, including issuer, audience, expiration, and granted scopes.

Replace the contents of `app/api/mcp/route.ts` with this handler:

**TypeScript**

```ts title="app/api/mcp/route.ts"
import type { AuthInfo } from '@modelcontextprotocol/server';
import { createMcpHandler, withMcpAuth } from 'mcp-handler';
import { z } from 'zod';

const handler = createMcpHandler((server) => {
  server.registerTool(
    'roll_dice',
    {
      description: 'Roll an N-sided die',
      inputSchema: z.object({ sides: z.number().int().min(2) }),
    },
    async ({ sides }) => {
      const value = 1 + Math.floor(Math.random() * sides);
      return {
        content: [{ type: 'text', text: `🎲 You rolled a ${value}!` }],
      };
    },
  );
});

const verifyToken = async (
  _req: Request,
  bearerToken?: string,
): Promise<AuthInfo | undefined> => {
  if (!bearerToken || bearerToken !== process.env.MCP_DEMO_TOKEN) {
    return undefined;
  }

  return {
    token: bearerToken,
    scopes: ['read:dice'],
    clientId: 'demo-client',
  };
};

const authHandler = withMcpAuth(handler, verifyToken, {
  required: true,
  requiredScopes: ['read:dice'],
  resourceMetadataPath: '/.well-known/oauth-protected-resource',
});

export { authHandler as GET, authHandler as POST };
```

**JavaScript**

```js title="app/api/mcp/route.js"
import { createMcpHandler, withMcpAuth } from 'mcp-handler';
import { z } from 'zod';

const handler = createMcpHandler((server) => {
  server.registerTool(
    'roll_dice',
    {
      description: 'Roll an N-sided die',
      inputSchema: z.object({ sides: z.number().int().min(2) }),
    },
    async ({ sides }) => {
      const value = 1 + Math.floor(Math.random() * sides);
      return {
        content: [{ type: 'text', text: `🎲 You rolled a ${value}!` }],
      };
    },
  );
});

const verifyToken = async (_req, bearerToken) => {
  if (!bearerToken || bearerToken !== process.env.MCP_DEMO_TOKEN) {
    return undefined;
  }

  return {
    token: bearerToken,
    scopes: ['read:dice'],
    clientId: 'demo-client',
  };
};

const authHandler = withMcpAuth(handler, verifyToken, {
  required: true,
  requiredScopes: ['read:dice'],
  resourceMetadataPath: '/.well-known/oauth-protected-resource',
});

export { authHandler as GET, authHandler as POST };
```

With this configuration, requests without a valid token receive `401`. If a verified token lacks a required scope, the handler returns `403`.

## Expose OAuth metadata endpoint

Publish [protected resource metadata](https://modelcontextprotocol.io/specification/latest/basic/authorization/authorization-server-discovery) so clients can find your authorization server. In `app/.well-known/oauth-protected-resource/route.ts`, replace the example issuer with your [authorization server issuer URL](https://datatracker.ietf.org/doc/html/rfc9728#name-protected-resource-metadata). Set `resourceUrl` to your public MCP endpoint, including `/api/mcp`:

**TypeScript**

```ts title="app/.well-known/oauth-protected-resource/route.ts"
import {
  protectedResourceHandler,
  metadataCorsOptionsRequestHandler,
} from 'mcp-handler';

const handler = protectedResourceHandler({
  authServerUrls: ['https://example-authorization-server-issuer.com'],
  resourceUrl: 'https://my-mcp-server.vercel.app/api/mcp',
});

const corsHandler = metadataCorsOptionsRequestHandler();

export { handler as GET, corsHandler as OPTIONS };
```

**JavaScript**

```js title="app/.well-known/oauth-protected-resource/route.js"
import {
  protectedResourceHandler,
  metadataCorsOptionsRequestHandler,
} from 'mcp-handler';

const handler = protectedResourceHandler({
  authServerUrls: ['https://example-authorization-server-issuer.com'],
  resourceUrl: 'https://my-mcp-server.vercel.app/api/mcp',
});

const corsHandler = metadataCorsOptionsRequestHandler();

export { handler as GET, corsHandler as OPTIONS };
```

After you deploy both routes, check that `/.well-known/oauth-protected-resource` returns your MCP endpoint and issuer. Try calling `roll_dice` without a token to verify that the server rejects the request, then repeat the call with a valid token that has the `read:dice` scope.

## Monitor tool calls

Use `mcp-handler` 2.4.0 or later for [MCP Observability](/docs/observability/mcp). [Register OpenTelemetry](/docs/observability/mcp#set-up-mcp-handler) in your Next.js `instrumentation.ts` or `instrumentation.js` file and redeploy. If you already call `registerOTel()`, don't also call `registerMcpOTel()`.

> **Warning:**
>
> Indexed MCP spans count toward your team's [tracing usage](/docs/observability/mcp#pricing-and-retention) and can incur charges.

In **Settings → Tracing**, [add a sampling rule](/docs/tracing/configure-tracing#turn-on-tracing) for `/api/mcp`. Run the Inspector command against your deployment again, then open [**Observability → MCP**](/docs/observability/mcp#inspect-mcp-traffic-in-the-dashboard). Select `roll_dice` in **Tools** to inspect latency and failures. Only sampled calls appear.

## Next steps

- [Connect your server to an MCP host](/docs/mcp/build#configure-an-mcp-host)
- [Call your tools from an agent](/docs/mcp/agents)
- [Query MCP traffic with the Vercel CLI](/docs/observability/mcp#query-mcp-data-from-the-vercel-cli)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)