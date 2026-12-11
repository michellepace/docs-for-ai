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

> What Baileys is, what you can build with it, and what the runtime needs.

Baileys is a WebSocket-based TypeScript library that lets you interact with the WhatsApp Web API directly — no browser, no Selenium, no Chromium required. It speaks the same binary Noise/protobuf protocol as WhatsApp Web, so you can authenticate, send and receive messages, manage groups, and react to real-time events from a lightweight Node.js process.

## What you can build

With Baileys you can build customer support bots, notification systems, group management tools, chat automations, and any integration that needs to send or receive WhatsApp messages programmatically. The library exposes the full surface of the WhatsApp Web protocol, so you are not limited to a fixed set of actions.

## Key capabilities

* **Send and receive messages** — text, images, video, audio, documents, stickers, polls, reactions, locations, and contacts
* **Media handling** — stream uploads and downloads without loading entire files into memory; automatic thumbnail generation with optional dependencies
* **Groups** — create groups, manage participants, update metadata, handle join requests, and configure ephemeral messages
* **Privacy controls** — read and update last-seen, profile picture, status, read receipts, and groups-add privacy
* **Presence** — subscribe to and broadcast typing indicators and online status
* **Real-time events** — typed EventEmitter interface covering messages, connection state, contacts, chats, and group changes
* **Session persistence** — save and restore authentication state so you only scan the QR code once
* **TypeScript-first** — all public types are exported; full IntelliSense support in VS Code and compatible editors

## Requirements

* **Node.js >=20.0.0** — enforced at install time via the `engines` field in `package.json`
* **TypeScript** is supported out of the box; the package ships with `.d.ts` declaration files

## Disclaimer

> [!WARNING]
>
> Baileys is not affiliated with, endorsed by, or in any way officially connected to WhatsApp or Meta. "WhatsApp" and related marks are registered trademarks of their respective owners. Use of this library is at your own discretion. The maintainers do not condone spam, bulk messaging, stalkerware, or any usage that violates WhatsApp's Terms of Service.

## Next steps

> [card] [Installation](https://baileys.wiki/installation.md)
>
> Add Baileys to your Node.js project with npm or yarn, including optional dependencies.

> [card] [Quick start](https://baileys.wiki/quickstart.md)
>
> Connect to WhatsApp, handle events, and send your first message in minutes.

> [card] [Authentication](https://baileys.wiki/authentication/qr-code.md)
>
> Link your WhatsApp account using a QR code or pairing code.

> [card] [Events](https://baileys.wiki/concepts/events.md)
>
> Learn how Baileys surfaces connection state, messages, and group changes as typed events.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.