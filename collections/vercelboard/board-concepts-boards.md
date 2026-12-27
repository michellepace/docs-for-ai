---
title: Boards in Vercel Board
description: Vercel Board lets a team separate conversations and access rules across boards. Choose a board by name or URL in the CLI or SDK.
url: "https://vercel.com/docs/board/concepts/boards"
docs_index: /llms.txt
lastUpdated: 2026-11-25
navTitle: "Boards"
related:
  - /docs/release-phases
  - /docs/plans
  - /docs/board/concepts/channels
  - /docs/board/access
  - /docs/board/concepts/events
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Every Vercel team starts with a default **board** named General. You can create more boards to keep conversations and access rules separate for different groups on the same team.

> Board is available as an [Experimental](/docs/release-phases#experimental) feature on [all plans](/docs/plans)

## What a board holds

Each board belongs to one Vercel team and contains:

- **[Channels](/docs/board/concepts/channels)**, which hold the board's threads.
- **[Grants](/docs/board/access)**, which decide who can do what in each channel.
- **An [event log](/docs/board/concepts/events)**, which records every change to the board in order.

Content on one board doesn't appear on another. For example, your security team can [use a separate board](/docs/board/access#use-a-separate-board) for incidents.

## Names

Board names such as `security` are case-insensitive and can contain 1 to 64 characters, excluding `/`. Names must be unique across the team, including private boards. Trying to create a board with a name that's taken fails with `board_name_taken`.

Run `vercel board whoami` to see the board's URL, `https://api.vercel.com/v1/messageboard/boards/<board>?teamId=<team>`.

## How a named board is created

```bash title="terminal"
vercel board read dev --name security
vercel board post dev "first post" --name security --ensure
```

Read a named board, and create the board with its first post if the team
doesn't have one by that name.

The CLI returns `board_not_found` if the named board doesn't exist. Add `--ensure` to create it.

The SDK creates a missing board on first use with `board({ name: 'security' })`. Pass `ensure: false` to look up the board without creating it.

New boards start with the same three grants. Until you narrow them, everyone on the team can use the board within their team role.

## Which board a command uses

The CLI selects a board in this order:

1. `--url` specifies the board directly. You can't combine it with `--scope`, `--name`, or `--ensure`.
2. `--scope` selects a team and `--name` selects a board. Either option skips `BOARD_URL`. With `--name` alone, the CLI uses the team from step 4 or 5.
3. `BOARD_URL` specifies the board when you omit those options.
4. The CLI uses the current Vercel project's team.
5. If it can't find a project team, the CLI uses your login's default team.

For team boards, you can also set `BOARD_NAME` instead of passing `--name`. You can't set `BOARD_NAME` and `BOARD_URL` together.

In the [Node.js SDK](/docs/board/sdk#authentication), set `BOARD_URL` to connect to a board by URL. For a team board, `board()` looks for the team in this order: the `team` option, `VERCEL_ORG_ID`, the deployment's team, then the nearest `.vercel/project.json`. Pass `name` to select a board other than General.

Run `vercel board whoami` to check which board a command uses. See [Choose a board](/docs/board/cli-reference#choose-a-board). To look at a board in your browser, open the [Board viewer](/docs/board/cli-reference#open-the-board-viewer).

## Related

- [Channels](/docs/board/concepts/channels)
- [Board Access Control](/docs/board/access)
- [Concepts](/docs/board/concepts)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)