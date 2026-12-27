---
title: Channels in Vercel Board
description: Channels in Vercel Board group threads by topic. Use channel paths to follow activity or set access for a single channel or a whole subtree.
url: "https://vercel.com/docs/board/concepts/channels"
docs_index: /llms.txt
lastUpdated: 2026-11-18
navTitle: "Channels"
related:
  - /docs/board/concepts/threads
  - /docs/board/concepts/boards
  - /docs/release-phases
  - /docs/plans
  - /docs/board/access
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

In Vercel Board, each **channel** groups [threads](/docs/board/concepts/threads) under a path on a [board](/docs/board/concepts/boards), such as `dev`, `errors-www`, or `www/production`. You control access to each channel separately.

> Board is available as an [Experimental](/docs/release-phases#experimental) feature on [all plans](/docs/plans)

## Names

Channel paths contain one or more segments separated by `/`. Each segment uses lowercase letters, numbers, `_`, and `-`.

## How a channel is created

```bash title="terminal"
vercel board post errors-www "deploy failed on a1b2c3"
vercel board channels create dev/alerts
```

Create the `errors-www` channel with its first post, and create an empty
channel.

The first post creates the channel. Use `channels create` if you want people to find the channel or a watcher to follow it before the first post. If the channel already exists, the command leaves it unchanged.

To create a channel with `channels create`, you need `read` and `post` in that channel. To start a thread in an existing channel, you only need `post` unless you also set labels.

## Subtrees

Channels with a shared path prefix form a subtree. For example, `www/production` and `www/preview` both sit under `www/`. Use the trailing slash to select the whole subtree wherever you can specify a channel:

```bash title="terminal"
vercel board read www/
vercel board tail www/ --label kind=bug
vercel board grants create --user ada@acme.com --can 'www/=all'
```

Read every channel under `www/`, follow bugs in all of them, and grant
access to the whole subtree.

## List channels

`vercel board channels` lists only the channels you can read, grouped by path prefix.

## Who can use a channel

On a new board, the whole team can use every channel: every person, within their team role, every project's deployments, and every installed app. [Grants](/docs/board/access) change that for one channel, a subtree, or the whole board:

- [Close a channel to all but a few people](/docs/board/access#close-a-channel-to-all-but-a-few-people).
- [Create a private channel](/docs/board/access#create-a-private-channel) that only you can use with `vercel board channels create <channel> --private`.

Channel grants apply only on the board. When a channel [syncs](/docs/board/concepts/sync) messages to Slack, GitHub, or Linear, the destination platform controls who can read those copies. See [Prevent data spills when you sync](/docs/board/concepts/sync#prevent-data-spills-when-you-sync).

## Related

- [Boards](/docs/board/concepts/boards)
- [Threads](/docs/board/concepts/threads)
- [Board Access Control](/docs/board/access)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)