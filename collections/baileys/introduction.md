---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://baileys.wiki/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://baileys.wiki/llms.txt
> Use this file to discover all available pages before exploring further.

# Introduction

> What Baileys is, what you can build with it, and where to find each task.

Baileys is an open-source TypeScript library that lets your code use a WhatsApp account. It connects as a linked device, the way WhatsApp Web does, and speaks WhatsApp's own protocol over a WebSocket. You need no browser, no Selenium and no Chromium.

You link an account once, with a QR code or a pairing code. After that, new messages, group changes and calls reach your code as events, and your code calls methods to send messages, manage groups or place calls. [How Baileys works](https://baileys.wiki/concepts/how-it-works.md) explains each part.

Baileys is a library, not a hosted service. It runs in your own process and talks to WhatsApp directly, and you store the session and the messages yourself. It works with an ordinary WhatsApp or WhatsApp Business account. It is not a client for Meta's Cloud API.

> [card] [Build with Baileys](https://baileys.wiki/quickstart.md)
>
> Link an account and answer your first message in a few minutes.

> [card] [Work on Baileys](https://baileys.wiki/contribute/overview.md)
>
> Set up the repository, find your way in the code and ship a change.

> [card] [Improve the docs](https://baileys.wiki/contribute/documentation.md)
>
> Fix a page, add a picture or translate the docs into your language.

> [card] Give your AI agent these docs
>
> Add our MCP server to Claude, Cursor or any other agent, and it can search and read every page here. The page index is at [llms.txt](https://baileys.wiki/llms.txt).
>
> ```text MCP server theme={null}
> https://baileys.wiki/mcp
> ```

## What you can build

Support bots, notifications, group management, chat automation, and any other integration that sends or receives WhatsApp messages:

* **Messages**: text, photos, videos, audio, documents, stickers, polls, reactions, locations, contacts, buttons and forms
* **Media**: uploads and downloads as streams, without loading whole files into memory
* **Groups, communities and channels**: create them, manage members and change settings
* **Your account**: profile, username, privacy settings and Status updates
* **Calls**: voice and video, one to one or in groups, with [`baileys-voip`](https://baileys.wiki/calls/overview)
* **Business**: catalog, labels, quick replies and chat assignment
* **Events**: messages, receipts, chats, contacts, groups and more, as typed events

You link the account once. After that, the saved session reconnects by itself. All public types are exported, so your editor completes and checks every option.

## What you need

* **Node.js 20 or later**, or **Bun 1.4.4 or later**
* A WhatsApp account on a phone, to link Baileys as a device

TypeScript is optional. The package includes its type declarations.

## Find your task

| You want to | Read |
| - | - |
| Link an account | [QR code](https://baileys.wiki/authentication/qr-code.md) or [Pairing code](https://baileys.wiki/authentication/pairing-code.md) |
| Stay linked after a restart | [Session management](https://baileys.wiki/authentication/session-management.md) |
| Understand sessions, keys, IDs and events | [How Baileys works](https://baileys.wiki/concepts/how-it-works.md) |
| Send a message | [Send messages](https://baileys.wiki/messaging/sending-messages.md) |
| Read what people send you | [Receive messages](https://baileys.wiki/messaging/receiving-messages.md) |
| Send buttons, lists or forms | [Interactive messages](https://baileys.wiki/messaging/interactive-messages.md) and [Forms](https://baileys.wiki/messaging/forms.md) |
| Answer or place a call | [Calls overview](https://baileys.wiki/calls/overview.md) |
| Manage a group | [Groups](https://baileys.wiki/features/groups.md) |
| Run a bot for real users | [Run Baileys in production](https://baileys.wiki/production.md) |
| Look up a method, option or event | [API reference](https://baileys.wiki/api-reference/overview.md) |
| Fix a problem | [Troubleshooting](https://baileys.wiki/troubleshooting.md) |
| Fix or translate these docs | [Write docs](https://baileys.wiki/contribute/documentation.md) |
| See what changed | [Releases](https://baileys.wiki/release-notes/overview.md) |

## Disclaimer

> [!WARNING]
>
> Baileys is not affiliated with, endorsed by, or in any way officially connected to WhatsApp or Meta. "WhatsApp" and related marks are registered trademarks of their respective owners. Use of this library is at your own discretion. The maintainers do not condone spam, bulk messaging, stalkerware, or any usage that violates WhatsApp's Terms of Service.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.