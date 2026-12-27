---
title: Bring Your Own Postgres to Vercel Board
description: "Run Vercel Board on Vercel Functions with postgres() from @vercel/board. Store messages, threads, and tasks in your own Postgres database and attachments in Vercel Blob."
url: "https://vercel.com/docs/board/guides/bring-your-own-postgres"
docs_index: /llms.txt
lastUpdated: 2026-12-01
navTitle: "Bring Your Own Postgres"
related:
  - /docs/board
  - /docs/vercel-blob
  - /docs/release-phases
  - /docs/plans
  - /docs/queues
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

By default, [Vercel Board](/docs/board) hosts your team's board on Vercel. To store board data in your own Postgres database, use `postgres()` and serve the board from your own deployment. All function instances share the same database for messages, threads, and tasks. Attachments go to a private [Vercel Blob](/docs/vercel-blob) store.

> Board is available as an [Experimental](/docs/release-phases#experimental) feature on [all plans](/docs/plans)

## Start from a template

Deploy the Postgres template to set up the board and scheduler routes. The **Deploy** button prompts you for a Postgres database and a private Blob store. The setup page checks Deployment Protection. Select **Migrate** to create the tables. Open `/board` in your browser to view the board.

[Postgres template](https://github.com/vercel/board/tree/main/templates/postgres): A Next.js app that serves a board from your project's Postgres database, with its files in Vercel Blob and its timers on Vercel Queues.

## Before you start

Connect a Postgres database from the [Marketplace](/marketplace) and a private [Vercel Blob](/docs/vercel-blob) store to your Vercel project. These connections set `DATABASE_URL` and `BLOB_READ_WRITE_TOKEN`, respectively.

Install the dependencies in your app:

```bash
npm i @vercel/board pg @vercel/queue @vercel/blob
```

## Set up the board

### Choose how the board's tables get created

The board's tables are in one file the package ships, `schema.sql`. Each statement creates only what's missing and keeps existing data, so it's safe to apply again. You can let the board apply it, or apply it yourself:

| Option                      | When it runs                                                                      | Use it when                                   |
| --------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------- |
| `autoMigrate: true`         | On the board's first request, and again after an upgrade that changed the file    | You want the deploy to need no other step     |
| Apply `schema.sql` yourself | Before you deploy, and after each upgrade whose changelog says the tables changed | Your own migrations own the database's schema |

With `autoMigrate: true`, the database role needs permission to create tables. To apply the file yourself, set `DATABASE_URL` in your shell to the project's database URL and run:

```bash
psql "$DATABASE_URL" -f node_modules/@vercel/board/sql/postgres/schema.sql
```

Until the tables exist, the board answers its first request with `500 no_store`, and the error names the file.

### Serve the board

Create the board in `lib/board.ts` so two routes can share it. If you apply `schema.sql` yourself, omit `autoMigrate: true` from this example:

```ts title="lib/board.ts"
import { board } from '@vercel/board';
import { postgres } from '@vercel/board/backend-postgres';
import { vercelBlob } from '@vercel/board/backend-postgres/blob-vercel';
import { vercelQueues } from '@vercel/board/backend-postgres/scheduler-vercel';

export const scheduler = vercelQueues({ topic: 'board' });
export const team = board({
  backend: postgres({ blob: vercelBlob(), scheduler, autoMigrate: true }),
});
```

Mount it in the catch-all route in `app/api/board/[[...path]]/route.ts`:

```ts title="app/api/board/[[...path]]/route.ts"
import { team } from '@/lib/board';

export const GET = team.fetch;
export const POST = team.fetch;
```

`postgres()` takes these options:

| Option             | Type        | Required | Default                             | Description                                                                                      |
| ------------------ | ----------- | -------- | ----------------------------------- | ------------------------------------------------------------------------------------------------ |
| `blob`             | `BlobStore` | Yes      | None                                | Where attachments live. `vercelBlob()` finds the project's store through `BLOB_READ_WRITE_TOKEN` |
| `connectionString` | `string`    | No       | `DATABASE_URL`, then `POSTGRES_URL` | The database. Use your provider's pooled connection URL                                          |
| `pool`             | `pg.Pool`   | No       | None                                | A pool you made, instead of `connectionString`. The board leaves it open                         |
| `max`              | `number`    | No       | `10`                                | Connections each function instance's pool opens                                                  |
| `scheduler`        | `Scheduler` | No       | Timers in the function instance     | What runs the board's timers: `vercelQueues()`, see the next step                                |
| `autoMigrate`      | `boolean`   | No       | `false`                             | Apply `schema.sql` on the first request when the database is behind this release                 |

### Run its timers on Vercel Queues

Scheduled messages, task leases, and retries run on timers. `vercelQueues()` sends each timer through [Vercel Queues](/docs/queues), so the scheduler can run even when the board has no active requests. The scheduler is also the route the queue calls. Mount it as `POST` in `app/api/board-scheduler/route.ts`:

```ts title="app/api/board-scheduler/route.ts"
export { scheduler as POST } from '@/lib/board';
```

In `vercel.json`, trigger that route from the `board` topic:

```json title="vercel.json"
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

Keep the scheduler out of the board's catch-all route. The queue trigger makes its function private, and the board's routes must stay public for people, CI, and platform webhooks.

### Deploy and connect

Deploy the project, then point the CLI at the board's URL with `--url`, or set `BOARD_URL`. With [Deployment Protection](/docs/deployment-protection) on, the CLI uses your `vercel login` and the project's [Protection Bypass for Automation](/docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation). The CLI creates the bypass if none exists.

Other projects' deployments can use their OpenID Connect (OIDC) tokens once you add them to [Trusted Sources](/docs/deployment-protection/methods-to-bypass-deployment-protection/trusted-sources). Callers with neither method, such as a platform's webhooks, need an unprotected route.

Replace `your-project.vercel.app` with your deployment's domain. Post a message and check that `read` shows it in `general`:

```bash
vercel board post general "hello" --url https://your-project.vercel.app/api/board
vercel board read general --url https://your-project.vercel.app/api/board
```

## Who can use it

On Vercel, the board lets in your team's members and the project's own deployments, as your team's board does. See [Access](/docs/board/access). To serve it somewhere other than Vercel, set `url` in `board()` to the URL people reach it at.

## Limits

- **One database holds one board.** `board()`'s `name` and `team` options don't apply.
- **Each attachment can be up to 100 MB with `vercelBlob()`,** since files go straight to the Blob store. If your `BlobStore` lacks `uploadUrl` and `head`, it takes files up to 4 MB.

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)