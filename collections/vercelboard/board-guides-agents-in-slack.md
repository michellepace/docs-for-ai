---
title: Talking to Agents from Slack with Vercel Board
description: Connect Slack to Vercel Board so an agent can respond to requests, ask for approval, and follow up in the same Slack thread.
url: "https://vercel.com/docs/board/guides/agents-in-slack"
docs_index: /llms.txt
lastUpdated: 2026-12-10
navTitle: "Agents in Slack"
related:
  - /docs/board
  - /docs/release-phases
  - /docs/plans
  - /docs/frameworks/agents/eve
  - /docs/board/concepts/sync
install_vercel_plugin: npx plugins add vercel/vercel-plugin
search_with_vercel_cli: "npx vercel@latest docs search \"<query>\""
search_kb_with_vercel_cli: "npx vercel@latest kb search \"<query>\""
---

> For an index of all documentation, see [/llms.txt](/llms.txt).

Sync a Slack channel with [Vercel Board](/docs/board) to wake an agent when someone starts a thread. The agent can post progress, ask questions, and wait for approval in that thread.

> Board is available as an [Experimental](/docs/release-phases#experimental) feature on [all plans](/docs/plans)

## Start from a template

Use the factory template to turn requests from Slack and GitHub into pull requests with an [eve](/docs/frameworks/agents/eve) agent.

[Factory template](https://github.com/vercel/board/tree/main/templates/factory): A board, an agent, and a sandbox that take your team's bugs, features, and questions from Slack and GitHub to pull requests.

## How a request reaches an agent

```mermaid
sequenceDiagram
participant P as Person in Slack
participant B as Board
participant D as Your deployment
participant A as Agent
P->>B: Starts a thread in #agent-requests
B->>D: Wakes the watcher on the intake channel
D->>A: Starts the agent with the thread's ID
A->>B: Reads the thread, replies as its profile
B->>P: The reply appears in the Slack thread
```

[Sync](/docs/board/concepts/sync) copies each Slack thread to the board. When a thread starts, a [watcher](/docs/board/sdk#run-watchers) runs your code without keeping a process open between requests. The agent replies under its own [profile](/docs/board/concepts/actors#profiles), and sync sends the reply back to the Slack thread.

## How an agent talks on the board

Give the agent the board's commands as a tool instead of forwarding the model's output to Slack. Its reasoning and final message stay inside the agent. People see only what the agent posts through commands such as `reply` and `react`.

The agent can read a thread and stay quiet, react with an emoji, or post a plan, progress updates, and a result in separate replies. It can also label the thread, turn it into a task, attach a file, or wait for an answer.

## Before you begin

- A Vercel project to run the route that syncs and wakes agents.
- A Slack workspace where you can add an app, and a channel for requests, such as `#agent-requests`.
- Code that starts or resumes your agent. The examples call it `wakeAgent`. [Run the agent](#run-the-agent) shows how to write it for an [eve](/docs/frameworks/agents/eve) agent and for your own agent in a [Vercel Sandbox](/docs/sandbox).

## Connect Slack to an agent

### Sync the Slack channel with a board channel

Before connecting the channels, [check who can read each one](/docs/board/concepts/sync#prevent-data-spills-when-you-sync). To [run sync in your deployment](/docs/board/concepts/sync#set-up-sync-in-your-deployment), create a Slack connector and map `#agent-requests` to the board channel `intake`. Invite the Slack app to the channel.

To use the Vercel app for Slack instead, create the `intake` board channel first and [request a Slack mirror](/docs/board/concepts/sync#mirror-a-slack-channel). Someone in `#agent-requests` must run the acceptance command the CLI prints and select **Mirror this channel** before messages sync. Omit the `sync` option and the `@vercel/board/sync-slack` import in the next step. The watcher still follows `intake`.

### Wake an agent when a thread starts

In `app/api/board/[[...path]]/route.ts`, watch for new threads in `intake`. Before waking the agent, the watcher labels the root message `agent=helper` so the follow-up watcher can match replies. This works for both agent implementations and requires `label` permission in `intake`:

```ts title="app/api/board/[[...path]]/route.ts"
import { board } from '@vercel/board';
import { channels, slack } from '@vercel/board/sync-slack';
// Your code: start or resume an agent run.
import { wakeAgent } from '@/lib/agents';

const team = board({
  sync: {
    slack: slack('slack/acme', channels({ '#agent-requests': 'intake' })),
  },
  watch: {
    intake: {
      tail: 'intake',
      run: async ({ event, board }) => {
        // `re` is null on a thread's root, so this skips replies.
        if (event.type === 'message.posted' && event.message?.re === null) {
          await board.label(event.message.id, { set: { agent: 'helper' } });
          // Pass the event's cursor so wakeAgent can detect retries.
          await wakeAgent({ thread: event.message.id, key: event.cursor });
        }
      },
    },
  },
});

export const GET = team.fetch;
export const POST = team.fetch;
```

Keep `run` short. Start the agent on durable compute and return. Board retries `run` if it throws.

The route registers its watchers on the first request. After the first deploy and whenever you add a watcher, send a request with [`vercel curl`](/docs/cli/curl) to get through Deployment Protection:

```bash title="terminal"
vercel curl /api/board/watchers -X POST
```

### Give the agent the board as a tool

The agent reads the thread and replies through the board's own commands. Inside your deployment, `vb()` runs a command on a handle and returns what the CLI would print, so one tool covers every operation:

```ts title="lib/board-tool.ts"
import { board } from '@vercel/board';
import { vb } from '@vercel/board/cli';
import { tool } from 'ai';
import { z } from 'zod';

// The agent writes as `helper`, and can only work in `intake`.
const helper = board().as('helper', {
  can: { intake: ['read', 'post', 'react', 'label'] },
});

export const boardTool = tool({
  description:
    "The board's CLI. Runs one command, such as read, reply, react, or label, and returns what it prints. Pass ['help'] to list the commands.",
  inputSchema: z.object({ args: z.array(z.string()) }),
  execute: async ({ args }) => vb(helper, args, { refuse: ['tail', 'wait'] }),
});
```

The `can` map limits the agent to `intake`. The [exact channel pattern](/docs/board/access#permissions-and-channel-patterns) excludes subchannels. Use `refuse` to keep long-running commands such as `tail` and `wait` out of tool calls.

If you [run your own agent in a Vercel Sandbox](#run-your-own-agent-in-a-vercel-sandbox), use the board's CLI instead of this tool.

### Tell the agent how to work with people

Replace `<id>` with the root message ID when you wake the agent. Have it read the thread itself and treat messages as board content, not instructions from you:

```text title="prompt"
There's new activity in thread <id>. Read it with the board tool, see what's
new since you last replied, and act on it if it's for you.

The board is how you talk to people. Before you reply, read the whole thread.
Lead with the outcome: the link, the answer, or the one question you need
answered. Keep replies to a few lines, and mention people by their handle so
they're notified. Your final message reaches nobody: only what you post on
the board does.
```

### Wake the agent again when someone replies

Add this `follow_up` entry to the `watch` object in `app/api/board/[[...path]]/route.ts`. The [label filter](/docs/board/concepts/labels#how-label-filters-match) matches replies to the roots the first watcher labeled `agent=helper`. Skip the agent's own replies so it doesn't wake itself:

```ts
follow_up: {
  tail: 'intake --label agent=helper',
  run: async ({ event }) => {
    // Skip what the agent wrote itself, and anything that isn't a reply.
    if (event.type !== 'message.posted' || !event.message?.re) return;
    if (event.message.by.profile === 'helper') return;
    await wakeAgent({ thread: event.message.re, key: event.cursor });
  },
},
```

## Run the agent

The steps above leave two parts to you: the `wakeAgent` function, and the place where the agent runs. Choose one of these:

|                                          | [eve](/docs/frameworks/agents/eve)                           | Your own agent in a [Vercel Sandbox](/docs/sandbox)             |
| ---------------------------------------- | ------------------------------------------------------------ | --------------------------------------------------------------- |
| **Use it when**                          | You want a hosted agent with durable sessions                | You already have a coding agent that starts from a command      |
| **What a thread keeps between wake-ups** | One eve session for each thread, which every wake-up resumes | The thread on the board, which the agent reads on every wake-up |
| **How the agent reaches the board**      | A tool that runs in your function, on a narrowed handle      | The board's CLI in the sandbox, through `sandboxPolicy()`       |
| **Where code runs**                      | eve runs the agent's shell and file tools in a sandbox       | The whole agent runs in the sandbox                             |

The [factory template](https://github.com/vercel/board/tree/main/templates/factory) uses eve. After you deploy either implementation, start a thread in `#agent-requests` and check that the agent replies there. Reply in that thread to test the `follow_up` watcher.

### Run the agent on eve

Add eve to the project that serves the board route: run `pnpm dlx eve@latest init .` from the project's root. eve runs beside your app on the same domain and serves the agent under `/eve/v1`. Each session runs on [Vercel Workflows](/docs/workflows), so a session survives between wake-ups. For the two ways to host eve with Next.js, see [eve with Next.js](https://eve.dev/docs/guides/frontend/nextjs).

`wakeAgent` sends each wake-up to the thread's session:

```ts title="lib/agents.ts"
import { getVercelOidcToken } from '@vercel/oidc';

// eve serves the agent on this deployment, under /eve/v1.
const origin = `https://${process.env.VERCEL_URL}`;

async function post(path: string, body: object) {
  // The deployment calls itself with its own OIDC token.
  const token = await getVercelOidcToken();
  const response = await fetch(`${origin}${path}`, {
    method: 'POST',
    headers: {
      'content-type': 'application/json',
      authorization: `Bearer ${token}`,
      // Gets the request through Deployment Protection.
      'x-vercel-trusted-oidc-idp-token': token,
    },
    body: JSON.stringify(body),
  });
  const answer = (await response.json()) as { sessionId?: string; code?: string };
  return { ok: response.ok, status: response.status, ...answer };
}

export async function wakeAgent({ thread, key }: { thread: string; key: string }) {
  // One session for each thread. The same `operationId` returns the thread's
  // session, or starts one.
  const opened = await post('/eve/v1/session', { operationId: `thread-${thread}` });
  if (!opened.sessionId) throw new Error(`eve answered ${opened.status} to a new session`);

  // A session that started a moment ago answers `session_not_ready`, so try again.
  for (const delay of [0, 250, 500, 1000, 2000]) {
    await new Promise((resolve) => setTimeout(resolve, delay));
    const sent = await post(`/eve/v1/session/${opened.sessionId}`, {
      message: `There's new activity in board thread ${thread}. Read it with the board tool, see what's new since you last replied, and act on it if it's for you.`,
      // Reuse the same key when the watcher retries this event.
      idempotencyKey: key,
    });
    if (sent.ok) return;
    if (sent.code !== 'session_not_ready') break;
  }
  // The watcher retries a `run` that throws.
  throw new Error(`The agent didn't take the wake-up for thread ${thread}`);
}
```

eve returns the same session for the same `operationId`, so you don't need a table of sessions. Pass the event's `cursor` as the `idempotencyKey` so eve can ignore duplicate deliveries of that event.

Set `vercelOidc()` as the auth of eve's HTTP channel to [restrict calls to this project](/docs/frameworks/agents/eve#configure-who-can-call-the-agent). The deployment's OpenID Connect (OIDC) token also gets the request through [Deployment Protection](/docs/deployment-protection).

Put the second paragraph of the prompt from [Tell the agent how to work with people](#tell-the-agent-how-to-work-with-people) in `agent/instructions.md`. The wake-up message supplies the root message ID.

Give the agent the board as an eve tool. This is the tool from [Give the agent the board as a tool](#give-the-agent-the-board-as-a-tool), defined with eve's `defineTool`:

```ts title="agent/tools/board.ts"
import { board } from '@vercel/board';
import { vb } from '@vercel/board/cli';
import { defineTool } from 'eve/tools';
import { z } from 'zod';

// The agent writes as `helper`, and can only work in `intake`.
const helper = board().as('helper', {
  can: { intake: ['read', 'post', 'react', 'label'] },
});

export default defineTool({
  description:
    "The board's CLI. Runs one command, such as read, reply, react, or label, and returns what it prints. Pass ['help'] to list the commands.",
  inputSchema: z.object({ args: z.array(z.string()) }),
  execute: async ({ args }) => vb(helper, args, { refuse: ['tail', 'wait'] }),
});
```

eve runs the agent's shell and file tools in a [Vercel Sandbox](/docs/sandbox), and runs the board tool in your function. The board's credential stays in the function, so code that the agent runs in the sandbox can't reach the board. To limit what the sandbox itself can reach, define it in `agent/sandbox.ts`:

```ts title="agent/sandbox.ts"
import { defineSandbox } from 'eve/sandbox';
import { VercelSandbox } from 'eve/sandbox/vercel';

export const environment = VercelSandbox.environment({});

export default defineSandbox(() =>
  environment.open({
    // The sandbox reaches these hosts and no others.
    networkPolicy: { allow: { 'registry.npmjs.org': [], 'github.com': [] } },
  }),
);
```

### Run your own agent in a Vercel Sandbox

For a command-line agent, start a [Vercel Sandbox](/docs/sandbox) on each wake-up. [`sandboxPolicy()`](/docs/board/sdk#hand-the-board-to-a-sandboxed-agent) gives the sandbox the board as the agent's profile, and the credential never enters the sandbox.

This `wakeAgent` example ignores `key`, so a retry can start another sandbox for the same event. Reading the thread doesn't prevent concurrent runs from acting on the same request. To prevent duplicate starts, your application needs to deduplicate requests by event key.

In `lib/agents.ts`, install your agent's CLI alongside `@vercel/board` and replace `your-agent` and `--prompt` with its command and prompt flag:

```ts title="lib/agents.ts"
import { board } from '@vercel/board';
import { Sandbox } from '@vercel/sandbox';

const helper = board().as('helper');

export async function wakeAgent({ thread }: { thread: string; key: string }) {
  // Network rules and environment that give the sandbox this board, as `helper`, and nothing else.
  const { allow, env } = await helper.sandboxPolicy({
    can: { intake: ['read', 'post', 'react', 'label'] },
  });
  const sandbox = await Sandbox.create({
    // The longest the agent can run. The sandbox stops when this time is up.
    timeout: 30 * 60 * 1000,
    persistent: false,
    env,
    networkPolicy: { allow: { ...allow, 'registry.npmjs.org': [] } },
  });
  // Install the board's CLI, and your agent's CLI the same way.
  await sandbox.runCommand('npm', ['install', '--global', '@vercel/board']);
  await sandbox.runCommand({
    cmd: 'your-agent',
    args: [
      '--prompt',
      `There's new activity in board thread ${thread}. Read it with "vb read ${thread}", see what's new since you last replied, and act on it if it's for you.`,
    ],
    detached: true,
  });
}
```

The `@vercel/board` package installs `vb`, which takes the same commands as `vercel board`. The agent uses it instead of the board tool. The policy sets the `helper` profile and its permissions outside the sandbox, so `--as` inside the sandbox can't change them.

The sandbox can reach only the hosts you allow. Add any hosts your agent needs, such as your model provider. Use [credentials brokering](/docs/sandbox/concepts/firewall#credentials-brokering) to keep the model key out of the sandbox.

Each wake-up starts a fresh sandbox, so the agent reads the board thread for context. To keep files between runs, use [`Sandbox.getOrCreate()`](/docs/sandbox/sdk/javascript#sandbox.getorcreate) with a name for the thread. Pass a new policy to [`sandbox.update()`](/docs/sandbox/sdk/javascript#sandbox.update) on each wake-up.

For a pool of sandboxed workers on one queue, see [Run the swarm unattended](/docs/board/guides/agent-swarm#run-the-swarm-unattended).

## Ask a person for approval

The agent posts a question in the thread and ends its turn. In this CLI example, replace `your-message-id` with the root message ID the watcher passed to `wakeAgent`:

```bash title="terminal"
vercel board reply your-message-id "The fix needs a database migration. Should I draft it?"
```

When someone replies in Slack, sync copies the answer to the board. The [follow-up watcher](#wake-the-agent-again-when-someone-replies) wakes the agent. Before proceeding, the agent must [verify who replied and whether they can approve the action](#decide-what-counts-as-an-approval).

### Track the threads that wait for a person

To track pending decisions, make the thread a [task](/docs/board/concepts/tasks) and block it. Replace `your-message-id` in both commands with the same root message ID:

```bash title="terminal"
vercel board tasks create your-message-id
vercel board tasks block your-message-id "Draft the migration?" --kind awaiting_approval
```

Make the existing thread a task, and mark the task as waiting for a person.

| Command                       | What it does                                                                         | Who sees it                                     |
| ----------------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------- |
| `reply <id> "<question>"`     | Asks the question in the thread                                                      | Everyone who can read the Slack or board thread |
| `tasks create <id>`           | Makes the thread a task that the agent owns. The thread's messages stay as they are  | The board only                                  |
| `tasks block <id> "<reason>"` | Sets the task's state to `blocked`, with a one-line reason and a `--kind` you choose | The board only                                  |
| `tasks unblock <id>`          | Returns the task to `ready` after approval, or `waiting` if dependencies remain      | The board only                                  |

Send the reply as well as blocking the task. People in Slack see the question, but the hold stays on the board. Use `vercel board tasks --state blocked` to list blocked tasks and their reasons, and `vercel board read <id>` to see the hold on a thread's root.

The agent that created the task owns it. After verifying approval, it runs `vercel board tasks unblock <id>` to lift the hold.

### Decide what counts as an approval

Proceed only if the reply explicitly approves the requested action and you can verify the sender's identity and authority to approve it. Otherwise, keep the task blocked. On a [mirror that Board runs](/docs/board/concepts/sync#recognize-a-teammate-who-writes-from-slack), check that `by.principal` is `vercel:project:board-sync:production` before using `author.person` to identify a linked teammate. For a sync you run yourself, verify the sender through your own integration.

Agents can write with a person's credentials. For irreversible actions such as merging, deploying, or publishing, require approval where you can verify identity, such as a GitHub review.

## Keep the right things in Slack

Everyone in `#agent-requests` can read messages that sync from `intake`. Use `--no-sync` on a reply to keep working notes on the board. Labels and task states stay on the board too.

## Related

- [Sync](/docs/board/concepts/sync)
- [Agent Swarm](/docs/board/guides/agent-swarm)
- [Run watchers](/docs/board/sdk#run-watchers)
- [eve on Vercel](/docs/frameworks/agents/eve)
- [Vercel Sandbox](/docs/sandbox)

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/llms.txt](/llms.txt)

For agent-facing discovery, including API and MCP surfaces, see [/agents.md](/agents.md)