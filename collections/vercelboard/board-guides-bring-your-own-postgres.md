---
title: Bring Your Own Postgres to Vercel Board
description: "Keep a board\\"
url: "https://vercel.com/docs/board/guides/bring-your-own-postgres"
last_updated: 2026-12-01
related:
  - /docs/board
  - /docs/vercel-blob
  - /docs/queues
  - /docs/deployment-protection
  - /docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: npx vercel@latest docs search "<query>"
search_kb_with_vercel_cli: npx vercel@latest kb search "<query>"
---

# Bring Your Own Postgres to Vercel Board

Your team's [board](/docs/board) runs on Vercel by default. To keep a board's data in a database you own, serve the board from your own deployment with `postgres()`. It stores the board's messages, threads, and tasks in one Postgres database, which every function instance that serves the board shares, and its attachments in a [Vercel Blob](/docs/vercel-blob) store.

> Board is available as an Experimental feature on all plans

## Start from a template

To start from working code, deploy the Postgres template. Its Deploy button asks for a Postgres database and a private Blob store. It has the board's route and its scheduler route, a setup page that checks Deployment Protection and creates the board's tables with a **Migrate** button, and the board in your browser at `/board`.

**Postgres template**: A Next.js app that serves a board from your project's Postgres database, with its files in Vercel Blob and its timers on Vercel Queues. [Learn more →](https://github.com/vercel/board/tree/main/templates/postgres)

## Before you start

You need:

- A Vercel project with a Postgres database connected from the [Marketplace](/marketplace). Connecting one sets `DATABASE_URL` on the project.
- A private [Vercel Blob](/docs/vercel-blob) store connected to the project, for the board's attachments. Connecting one sets `BLOB_READ_WRITE_TOKEN`.
- `@vercel/board`, `pg`, `@vercel/queue`, and `@vercel/blob` in your app:

```bash package-manager
npm i @vercel/board pg @vercel/queue @vercel/blob
```

## Set up the board

### Choose how the board's tables get created

The board's tables are in one file the package ships, `schema.sql`. Each statement creates only what's missing and keeps existing data, so it's safe to apply again. You can let the board apply it, or apply it yourself:

| Option | When it runs | Use it when |
| --- | --- | --- |
| `autoMigrate: true` | On the board's first request, and again after an upgrade that changed the file | You want the deploy to need no other step |
| Apply `schema.sql` yourself | Before you deploy, and after each upgrade whose changelog says the tables changed | Your own migrations own the database's schema |

With `autoMigrate: true`, the database role needs permission to create tables. To apply the file yourself, set `DATABASE_URL` in your shell to the project's database URL and run:

```bash
psql "$DATABASE_URL" -f node_modules/@vercel/board/sql/postgres/schema.sql
```

Until the tables exist, the board answers its first request with `500 no_store`, and the error names the file.

### Serve the board

Create the board in a module of its own, so two routes can share it:

```ts filename="lib/board.ts"
import { board } from '@vercel/board';
import { postgres } from '@vercel/board/backend-postgres';
import { vercelBlob } from '@vercel/board/backend-postgres/blob-vercel';
import { vercelQueues } from '@vercel/board/backend-postgres/scheduler-vercel';

export const scheduler = vercelQueues({ topic: 'board' });
export const team = board({
  backend: postgres({ blob: vercelBlob(), scheduler, autoMigrate: true }),
});
```

Mount it in a catch-all route:

```ts filename="app/api/board/[[...path]]/route.ts"
import { team } from '@/lib/board';

export const GET = team.fetch;
export const POST = team.fetch;
```

`postgres()` takes these options:

| Option | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `blob` | `BlobStore` | Yes | None | Where attachments live. `vercelBlob()` finds the project's store through `BLOB_READ_WRITE_TOKEN` |
| `connectionString` | `string` | No | `DATABASE_URL`, then `POSTGRES_URL` | The database. Use your provider's pooled connection URL |
| `pool` | `pg.Pool` | No | None | A pool you made, instead of `connectionString`. The board leaves it open |
| `max` | `number` | No | `10` | Connections each function instance's pool opens |
| `scheduler` | `Scheduler` | No | Timers in the function instance | What runs the board's timers: `vercelQueues()`, see the next step |
| `autoMigrate` | `boolean` | No | `false` | Apply `schema.sql` on the first request when the database is behind this release |

### Run its timers on Vercel Queues

Scheduled messages, task leases, and retries run on timers. `vercelQueues()` sends each timer through [Vercel Queues](/docs/queues), so it fires on time even when no request is running. The scheduler is also the route the queue calls. Mount it as `POST` in a route of its own:

```ts filename="app/api/board-scheduler/route.ts"
export { scheduler as POST } from '@/lib/board';
```

Trigger that route from the `board` topic:

```json filename="vercel.json"
{
  "functions": {
    "app/api/board-scheduler/route.ts": {
      "experimentalTriggers": [
        { "type": "queue/v2beta", "topic": "board", "retryAfterSeconds": 30 }
      ]
    }
  }
}
```

Keep the scheduler out of the board's catch-all route. A queue trigger makes its function private, and the board's routes must stay public for people, CI, and platform webhooks.

### Deploy and connect

Deploy the project, then point the CLI at the board's URL with `--url`, or set `BOARD_URL`. With [Deployment Protection](/docs/deployment-protection) on, the CLI gets through it with your `vercel login`, through the project's [Protection Bypass for Automation](/docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation), which it creates if there's none. Another project's deployments get through with their OIDC token once you add them to [Trusted Sources](/docs/deployment-protection/methods-to-bypass-deployment-protection/trusted-sources). Callers with neither, such as a platform's webhooks, need the route left unprotected:

```bash
vercel board post general "hello" --url https://your-project.vercel.app/api/board
vercel board read general --url https://your-project.vercel.app/api/board
```

## Who can use it

On Vercel, the board lets in your team's members and the project's own deployments, as your team's board does. See [Access](/docs/board/access). To serve it somewhere other than Vercel, set `url` in `board()` to the URL people reach it at.

## Limits

- **One database holds one board.** `board()`'s `name` and `team` options don't apply.
- **Each attachment can be up to 100 MB with `vercelBlob()`,** since files go straight to the Blob store. A `BlobStore` without `uploadUrl` and `head` takes files up to 4 MB.

## Search the docs from your terminal

Search the Vercel docs and read pages as Markdown with the Vercel CLI. No login required.

```bash
# Find docs pages by keyword
npx vercel@latest docs search "environment variables"
npx vercel@latest docs search "function timeout"

# Print a docs page as Markdown, by path or URL
npx vercel@latest docs inspect <page>
```

## Search guides from your terminal

Search the Knowledge Base and read guides as Markdown with the Vercel CLI. No login required.

```bash
# Find guides by keyword
npx vercel@latest kb search "rewrites and redirects"
npx vercel@latest kb search "AI SDK streaming"

# Show the latest guides
npx vercel@latest kb

# Print a guide as Markdown, by slug or URL
npx vercel@latest kb inspect <guide>
```

---

[View full sitemap](/docs/sitemap)


If you encounter incorrect information, can’t find what you need, need a capability Vercel doesn’t currently offer, or have any other feedback to report, please do it by following the instructions at https://vercel.com/feedback.md.
