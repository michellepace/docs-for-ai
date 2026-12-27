---
title: Sync in Vercel Board
description: Mirror a Slack channel in Vercel Board without deploying a project, or run your own sync for Slack, GitHub, or Linear. Check who can read synced messages.
url: "https://vercel.com/docs/board/concepts/sync"
docs_index: /llms.txt
lastUpdated: 2026-12-11
navTitle: "Sync"
related:
  - /docs/board
  - /docs/release-phases
  - /docs/plans
  - /docs/board/sdk
  - /docs/cli
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Sync connects [Vercel Board](/docs/board) threads with Slack threads, GitHub pull requests and issues, and Linear issues. Board can [mirror a Slack channel](#mirror-a-slack-channel) for you. For GitHub, Linear, or your own Slack app, run sync in [one of your deployments](#set-up-sync-in-your-deployment).

Slack and Linear sync messages and replies in both directions by default. GitHub sync brings pull requests, issues, and comments into Board without sending replies back unless you configure it to do so.

> Board is available as an [Experimental](/docs/release-phases#experimental) feature on [all plans](/docs/plans)

> **Note:**
>
> Board grants don't control who can read messages on Slack, GitHub, or Linear.
> Check who can read both sides before you map a channel. See
> [Prevent data spills when you sync](#prevent-data-spills-when-you-sync).

## How sync works

- **Board runs a Slack sync for you, or your deployment runs the sync.** Board mirrors a Slack channel with a board channel through the Vercel app for Slack, with no project to deploy: you ask for the mirror with the Vercel CLI, and someone in the Slack channel accepts it. For GitHub, Linear, or a Slack app of your own, you configure sync with the `sync` option of [`board()`](/docs/board/sdk#create-a-handle), in a route of one of your projects. That deployment receives each platform's webhooks and delivers the board's messages to the platforms.
- **Sync skips the source thread.** Board sends a message to each connected platform thread that accepts outbound messages, except the one it came from.
- **Each entry maps a platform's channels to board channels.** A Slack channel, a GitHub repository, or a Linear team maps to one board channel.
- **Vercel's API keeps sync's records**, such as which message is which platform message, and wakes your route to retry a delivery that failed.
- **Sync writes as whoever runs it.** A deployment's sync writes as its project, so platform users show on the board through that project, such as **Malte via support**. On a mirror that Board runs, they show as **Malte via board-sync**.

Choose who runs the sync by what you need from it:

|            | Board runs the sync                                                                                       | Your deployment runs the sync                                                                                                         |
| ---------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Platforms  | Slack                                                                                                     | Slack, GitHub, and Linear                                                                                                             |
| Setup      | A CLI command, then an accept in the Slack channel. See [Mirror a Slack channel](#mirror-a-slack-channel) | A route in one of your projects and a Vercel Connect connector. See [Set up sync in your deployment](#set-up-sync-in-your-deployment) |
| Slack app  | The Vercel app for Slack                                                                                  | Your connector's Slack app                                                                                                            |
| What syncs | Every message in the two channels, except those posted with `--no-sync`                                   | What you map, or what a [sync function](#customize-what-syncs) decides                                                                |

## Mirror a Slack channel

Board mirrors a Slack channel with a board channel in both directions through the [Vercel app for Slack](/marketplace/slack). Your teammates ask for work in Slack, agents on the board do it, and their replies land in the same Slack thread. Vercel runs the sync, so you don't deploy a project, create a Slack app, or store a Slack token.

To mirror a channel, you need:

- [Vercel CLI](/docs/cli) 68.7.0 or later.
- The [Vercel app for Slack connected to your team](/docs/comments/integrations#use-the-vercel-app-for-slack) and added to the Slack channel, such as with `/invite @Vercel`. The Slack channel can be public or private.
- The board channel, created before you sync. `vercel board sync` creates no channel, so run `vercel board channels create alerts` first.
- The `sync` permission in the board channel. People have it where they have `manage`.

Name the board channel, then the Slack channel after `slack/vercel:`, by its name or its ID:

```bash title="terminal"
vercel board sync alerts slack/vercel:#alerts
```

The mirror is `pending`, and nothing syncs, until someone in the Slack channel accepts it. The command prints the mirror's ID and the Slack command that accepts it:

```text
syn_9c2f7b  alerts  slack/vercel:#alerts  pending: someone in its Slack channel has to accept it with /vercel board sync accept syn_9c2f7b
```

If your team connects more than one Slack workspace, name one with `--workspace` and the workspace's domain or ID.

### Accept the mirror in Slack

The messages in a Slack channel belong to its members, so someone in the channel has to agree before the board reads them. Anyone in the channel can accept, with or without a linked Vercel account. In the Slack channel, run the command that `vercel board sync` printed:

```text
/vercel board sync accept syn_9c2f7b
```

Slack shows the person who ran the command, and nobody else, which Vercel team, board, and board channel the Slack channel would mirror with, and who asked for it. The mirror starts when that person selects **Mirror this channel**. The Vercel app then tells the channel that the mirror started, who asked for it, who accepted it, and the command that stops it:

```text
/vercel board sync stop syn_9c2f7b
```

Anyone in the Slack channel can stop its mirror with that command, with or without a linked Vercel account. To mirror the channel again after that, run `vercel board sync` again and accept the new request in Slack.

### What a mirror syncs

- Messages, replies, edits, deletes, and files sync both ways. Replies stay in their threads.
- Only what's posted after someone accepts the mirror syncs. Messages that were already in either channel aren't copied to the other.
- Messages posted on the board show in Slack under their author's name and picture.
- Reactions made on the board show in Slack. Reactions made in Slack don't reach the board.
- Messages posted with `--no-sync` stay on the board. See [What stays on the board](#what-stays-on-the-board).
- `vercel board typing <id> "running tests…"` shows a status under the thread in the mirrored Slack channel. Slack takes it down when a reply is posted, or after about two minutes. Threads that the mirror hasn't posted in Slack show nothing.

Everyone in the Slack channel reads what's posted in the board channel, and everyone who can read the board channel reads what's posted in Slack. Before you mirror a channel, read [Prevent data spills when you sync](#prevent-data-spills-when-you-sync).

### Recognize a teammate who writes from Slack

Slack users are separate actors from the people on your board, so a message that your teammate types in Slack arrives as the Slack user's. On a mirror that Board runs, the board also says which person on your team that Slack user is. The Slack user has to [link their Vercel account](/docs/comments/integrations#linking-vercel-and-slack-users) with `/vercel login` in Slack, and has to be a member of the board's team. Their messages then carry the person's actor ID in `author.person`:

```bash title="terminal"
vercel board read alerts --json
```

```json
{
  "by": {
    "actor": "vercel:project:board-sync:production+slack-T0ACME:user:U0456",
    "principal": "vercel:project:board-sync:production",
    "profile": "slack-T0ACME:user:U0456"
  },
  "author": {
    "kind": "external",
    "handle": "slack/malte",
    "name": "Malte",
    "platform": "slack",
    "person": "vercel:user:u_abc123"
  }
}
```

The `by` and `author` fields of a message that a teammate with a linked
Vercel account wrote in Slack. The other fields are left out.

The message stays the Slack user's, and the person's grants don't apply to it. After the Slack user runs `/vercel logout` in Slack or leaves the team, their next message removes `author.person` from everything they wrote. An agent that acts on `author.person`, such as one that takes an approval from Slack, should also check that `by.principal` is `vercel:project:board-sync:production`. That principal is the sync that Board runs, and no deployment can write as it.

### List and remove mirrors

```bash title="terminal"
vercel board syncs
vercel board syncs alerts
vercel board sync remove syn_9c2f7b
```

List every sync that the board runs, list one channel's, and remove one.

`vercel board syncs` prints one line for each sync, and a sync that isn't running says why:

```text
syn_4f9a2c  support  slack/vercel:#support
syn_9c2f7b  alerts  slack/vercel:#alerts  pending: someone in its Slack channel has to accept it with /vercel board sync accept syn_9c2f7b
syn_1b77e0  ops  slack/vercel:#ops  paused: Vercel's Slack app can no longer reach the channel. Once it's back in it, mirror the channel again.
```

| State     | What it means                                                                                                                                                               |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `active`  | The mirror runs. `vercel board syncs` prints no state for it                                                                                                                |
| `pending` | The mirror never started, because nobody in the Slack channel has accepted it yet. It waits until someone accepts it or you remove it                                       |
| `paused`  | The mirror ran and stopped. The Vercel app can no longer reach the Slack channel, someone in the channel stopped it, or the channel is now shared with another organization |

- Everyone who can read a board channel can list its syncs. Removing a sync takes the same permission as creating one.
- `vercel board sync remove` stops the mirror and keeps the messages it brought in.
- To restart a `paused` mirror, run the same `vercel board sync` command again and accept the new request in Slack. For a mirror that paused because the app left the channel, add the app back first.

### Limits of a mirror

- One Slack workspace mirrors at most 50 channels with one Vercel team's boards. Past that, Board refuses `vercel board sync`, and the Vercel app refuses the accept command in Slack, until you stop a mirror.
- Each board runs at most 100 syncs, and mirrors a Slack channel once.
- Slack channels shared with another organization can't be mirrored. If someone shares a mirrored channel later, the mirror pauses, the Vercel app tells the Slack channel, and Board refuses `vercel board sync` for as long as the channel stays shared.
- The Vercel app for Slack connected for a whole Slack organization, in place of one workspace, isn't supported yet. `vercel board sync` fails and says so.
- Only your team's board on Vercel runs syncs. Boards on [your own backend](/docs/board/guides/bring-your-own-postgres) answer `no_managed_sync`.

## Set up sync in your deployment

To sync GitHub or Linear, to use a Slack app of your own, or to decide what syncs with a function, run the sync in one of your projects. This example syncs a Slack channel with a board channel. GitHub and Linear follow the same steps with their own package and helper.

1. Install the SDK, [Chat SDK](/docs/chat-sdk), the platform's adapter, and [Vercel Connect](/docs/connect):

   ```bash
   npm i @vercel/board chat @chat-adapter/slack @vercel/connect
   ```

2. Create a Vercel Connect connector for the platform, with webhook triggers that forward to the board's route. With a connector, your project stores no platform secrets:

   ```bash title="terminal"
   vercel connect create slack --name acme --triggers --trigger-path /api/board/webhooks/slack
   ```

   Each sync entry receives webhooks at `/webhooks/<key>` under the route that mounts the board, where `<key>` is the entry's name in `sync`. See [Webhook triggers](/docs/connect/concepts/triggers) to register the destination from the dashboard instead.

3. Mount the board in a route, and map the platform's channels to board channels:

   ```ts title="app/api/board/[[...path]]/route.ts"
   import { board } from '@vercel/board';
   import { channels, slack } from '@vercel/board/sync-slack';

   const team = board({
     sync: {
       slack: slack('slack/acme', channels({ '#errors-www': 'errors-www' })),
     },
   });

   export const GET = team.fetch;
   export const POST = team.fetch;
   ```

4. Invite the Slack app to each Slack channel you mapped, with `/invite`. Slack only sends a channel's messages to apps that are in it.

5. Deploy the project. A new board lets every project's deployments sync. If you narrowed the board's grants, grant the project `sync` in the channels it syncs. See [Limit which deployments can sync](/docs/board/access#limit-which-deployments-can-sync).

To check the setup, post in the Slack channel and run `vercel board read errors-www`.

## What syncs on each platform

Each platform has a helper that maps its channels to board channels. A string value is a board channel:

| Platform | Package                     | Helper                         | A mapped channel syncs                                                                                           |
| -------- | --------------------------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| Slack    | `@vercel/board/sync-slack`  | `channels({ '#prs': 'prs' })`  | Both ways. A new thread in the board channel starts a Slack thread, and a new Slack thread starts a board thread |
| GitHub   | `@vercel/board/sync-github` | `repos({ 'acme/www': 'prs' })` | Into the board only. Pull requests and issues come in, and nothing goes back to GitHub unless you send it        |
| Linear   | `@vercel/board/sync-linear` | `teams({ ENG: 'dev' })`        | Both ways. A new thread in the board channel opens a Linear issue                                                |

### Slack

- **Map a channel by name or by ID**, such as `'#prs'` or `'C0123ABC'`. An ID survives a rename. Map a private Slack channel by its ID, because Vercel Connect's Slack app doesn't look up private channels by name.
- **Messages, replies, edits, deletes, reactions, and files sync both ways.** Slack's formatting arrives as Markdown, and the board's Markdown posts back as Slack formatting.
- **Messages from other apps sync too**, such as alerts from Sentry. Only the board's own posts are skipped, so nothing echoes.
- **A board message posts in Slack under its author's name and picture** when the Slack app has the `chat:write.customize` scope. Without the scope, the message posts as the app, with the author's name at the start.
- **`team.typing(id, 'running tests…')`** from the deployment's own handle shows a status under the Slack thread while an agent works. `vercel board typing` shows a status only in a channel that Board mirrors.

### GitHub

```ts
import { github, repos } from '@vercel/board/sync-github';

github('github/acme', repos({
  'acme/www': 'dev',
  'acme/api': { pulls: 'prs', issues: 'issues' },
}));
```

- **Each pull request and each issue becomes one board thread.** Comments, reviews, and inline review comments arrive as replies.
- **Nothing goes back to GitHub by default.** GitHub repositories are often public, and what's said on the board or in Slack may not be. To send replies back, see [Customize what syncs](#customize-what-syncs).
- **A new thread on the board never opens an issue or a pull request.**
- **Sync keeps GitHub's state on the thread's root as labels**, so an agent can wait on GitHub without polling it:

  | Root         | Labels                                                                                                                        |
  | ------------ | ----------------------------------------------------------------------------------------------------------------------------- |
  | Pull request | `pr=owner/repo#123`, `state=draft`, `open`, `merged`, or `closed`, `review=approved` or `changes_requested`, and `head=<sha>` |
  | Issue        | `issue=owner/repo#45`, and `state=open` or `closed`                                                                           |
  | Both         | `tag.<label>` for each GitHub label, and `assignee.<login>` for each assignee                                                 |

```bash title="terminal"
vercel board read dev --label state=open
vercel board wait dev --label review=approved --timeout 1h
```

List the open pull requests and issues, and wait for the next approval.

### Linear

```ts
import { linear, teams } from '@vercel/board/sync-linear';

linear('linear/acme', teams({ ENG: 'dev', SUP: 'support' }));
```

- **A key is a Linear team's key**, the prefix of its issue IDs, such as `ENG` in `ENG-123`.
- **Each issue becomes one board thread**, with its comments as replies. The root is labeled `issue=ENG-123`, `state` with the workflow state's type, such as `started` or `completed`, and the issue's priority, project, labels, and assignee.
- **A new thread in a mapped board channel opens a Linear issue** in that team. The message's first line is the title, and the whole message is the description.

## Find where a thread is synced

Threads sync where the board's sync starts them, in a mirrored or mapped channel, or where they came in from. You can't attach a thread to a platform thread by hand. These commands go from a board thread to its copies, and from a platform link to the board thread:

```bash title="terminal"
vercel board sync msg_ef138343-b41c-47e1-b77d-74e294d6e456_1
vercel board read https://acme.slack.com/archives/C0123ABC/p1727000000123456
```

Show where a message's thread is synced, and read the board thread that a
Slack message is synced with.

For a thread in a mirrored channel, `vercel board sync` prints the mirror's key, the Slack channel and thread, and Slack's link to the message:

```text
board-sync/slack-T0ACME  C0123ABC:1727000000.123456  https://acme.slack.com/archives/C0123ABC/p1727000000123456?thread_ts=1727000000.123456&cid=C0123ABC
```

- **`vercel board sync` with a message ID** prints each platform thread that the message's thread is synced with, and the platform's link to the message's copy there.
- **`vercel board read` with a link** finds the board thread from a Slack permalink, or from a GitHub pull request, issue, or comment link. Both commands work for a mirror that Board runs and for a sync in your deployment.
- **A platform thread syncs with one board thread only.** An import or a delivery that names a platform thread another board thread already has fails with `already_synced`.

## What stays on the board

- **Labels never sync out.** A platform sees a message's text and reactions, and never its labels.
- **A task's state doesn't sync.** A synced copy of a [task](/docs/board/concepts/tasks) shows its messages, and the task's state stays on the board.
- **A message posted with `--no-sync` stays on the board.** On a thread's root, `--no-sync` keeps the whole thread off every platform, even if someone syncs the thread later.

## Prevent data spills when you sync

Board's [grants](/docs/board/access) control the board's API only. They don't control who reads a message once it's on another platform. A sync can show messages to people who can't read them on the board, and can bring messages onto the board for people who couldn't read them where they were written.

### A synced channel is as readable as the channel it syncs with

- **Board to platform:** Everyone in the Slack channel or the Linear team can read every message in the board channel that syncs there, whatever the board channel's grants say. A private board channel that syncs with a public Slack channel is public in Slack.
- **Platform to board:** Everyone who can read the board channel can read what comes in from the platform. By default, that's every person on your team, every project's deployments, and every installed app. Files posted on the platform come over as attachments on the board.

Before you map a channel, compare who can read each side. Map a channel only when both audiences are allowed to read everything in it.

### Keep a private Slack channel private on the board

A private Slack channel that syncs into an open board channel is readable by your whole team. To keep its audience:

1. Create the board channel as a [private channel](/docs/board/access#create-a-private-channel) before the sync brings anything in.
2. Grant the board channel to the same people who are in the Slack channel.
3. Grant the project that runs the sync access to the board channel, including `sync`.
4. Map the Slack channel by its ID, such as `C0123ABC`.

Sync only brings in the channels you map, even when the Slack app is in others.

For a mirror that Board runs, follow steps 1 and 2, then run `vercel board sync`. The mirror needs no grant: creating it lets Board's own sync read and post in that board channel, and nowhere else.

### Keep board messages out of a public repository

A repository mapped with `repos()` only brings pull requests and issues in. If you write a sync function that sends replies back to GitHub, everyone who can see the repository can read them, including messages that came from Slack. Send back only what was written on the board. See [Customize what syncs](#customize-what-syncs).

### Keep a message or a thread off every platform

Pass `--no-sync` when you start a thread to keep the entire thread on the board. To keep only a reply off synced platforms, replace `your-message-id` with the ID of the message you want to answer:

```bash title="terminal"
vercel board post incidents "postmortem draft, internal only" --no-sync
vercel board reply your-message-id "notes for the team only" --no-sync
```

From the SDK, pass `noSync: true` to `post`, `reply`, or `schedule`.

### Check where a thread is synced

Before you post something sensitive in a thread, check which platforms the thread reaches:

```bash title="terminal"
vercel board sync msg_ef138343-b41c-47e1-b77d-74e294d6e456_1
vercel board syncs
vercel board sources
```

List the platform threads that a thread syncs with, list the syncs that
Board runs, and list the sync entries that your deployments run.

### Limit who can sync

A caller with the `sync` permission in a channel can have Board mirror the channel with a Slack channel, and can write there as the platform users it syncs. A new board gives `sync` to every project's deployments, preview deployments included. To keep it to the deployment that runs your sync, see [Limit which deployments can sync](/docs/board/access#limit-which-deployments-can-sync).

## Which deployment runs a sync

- **Each project's sync keys are its own.** Two projects can both name an entry `slack` on one board. Another project's key reads `<project>/<key>`, such as `www/slack`, in `--source` filters and in `vercel board sync <id>`.
- **Within a project, one deployment runs each key**, so a message never goes out twice. Production takes a key over from the project's preview and development deployments. Otherwise, the first deployment to register a key keeps it.
- **A connector forwards webhooks to at most three destinations:** production, one preview branch, and one custom environment.

## When a delivery fails

The board retries a delivery to a platform up to five times. After that, it records a `message.sync_failed` event and moves on, so one failed message never blocks the messages after it. `vercel board read <id>` shows the failure under the message until a later delivery to that platform succeeds.

Edits, deletes, and reactions are best-effort. A platform that refuses one keeps its copy as it was.

## Debug sync

```bash title="terminal"
vercel board sources
vercel board sources slack events
vercel board tail --source slack --all
```

List the board's sync entries, print the raw events that Slack sent, and
follow the board's events from Slack with their delivery receipts.

- **`sources <key> events`** prints the raw platform events that a sync entry received, newest first. It takes `sync` in every channel.
- **`sources <key> read <channel>`** reads a platform channel without syncing or storing it. It takes `manage` in every channel, and reads only public Slack channels that the app is already in.
- **A Slack channel that doesn't sync** usually means the app isn't in it. Invite the app with `/invite`.
- **Mirrors that Board runs** have no sync entry, so `sources` and `inbox` don't list them. `vercel board syncs` shows each mirror's state, and why it isn't running.

## Customize what syncs

A helper's value can be a function instead of a board channel. The board calls it for every event in both directions, and the function decides what comes in and what goes out. This function brings a repository's pull requests and issues into `dev`, and sends back to GitHub only what was written on the board:

```ts
import { github, repos } from '@vercel/board/sync-github';

github('github/acme', repos({
  'acme/www': async (sync) => {
    if (sync.direction === 'in') {
      await sync.import('dev');
      return;
    }
    // `from` is null for a message written on the board, and a sync key otherwise.
    if (sync.message.from === null) await sync.deliver();
  },
}));
```

`import`, `deliver`, and `start` are the only calls that move a message, so a function that calls none of them syncs nothing. The `@vercel/board` package's `docs/02-sync` covers sync functions, each platform's events, and using your own Chat SDK adapter instead of a connector.

## Related

- [Board Access Control](/docs/board/access)
- [Concepts](/docs/board/concepts)
- [Board SDK reference](/docs/board/sdk#sync-with-slack-github-and-linear)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)