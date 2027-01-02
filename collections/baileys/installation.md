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

# Installation

> Install Baileys from npm, and add the optional packages for thumbnails, link previews and SQLite sessions.

Baileys is on npm as `baileys`:

```bash npm theme={null}
npm install baileys
```

```bash yarn theme={null}
yarn add baileys
```

```bash pnpm theme={null}
pnpm add baileys
```

```bash bun theme={null}
bun add baileys
```

You need **Node.js 20 or later**, or **Bun 1.4.4 or later** (see [Use Baileys on Bun](#use-baileys-on-bun)). On an older Node.js, the installation stops with an error. Check your version with `node --version`.

> [!NOTE]
>
> Every release is also published as `@whiskeysockets/baileys`, with the same code and version. Projects that already use that name can keep it. Install only one of the two. The examples in this documentation import from `baileys`, so change the import if you installed the other one.

## Import Baileys

`makeWASocket` is the default export. Everything else is a named export:

```typescript theme={null}
import makeWASocket, { DisconnectReason, useSqliteAuthState } from 'baileys'
```

Baileys is an ES module. Set `"type": "module"` in your `package.json`, or [load it from CommonJS](https://baileys.wiki/migration/v7.md#esm-only) with `await import('baileys')`.

## Optional packages

Baileys works without these. Install the ones you need:

| Package | What it adds |
| - | - |
| `sharp` or `jimp` | Image thumbnails, large link preview images, and updates to profile and channel pictures |
| `link-preview-js` | [Link previews](https://baileys.wiki/messaging/sending-messages.md#link-previews) in text messages |
| `better-sqlite3` | [SQLite sessions](#sqlite-sessions) on a Node.js without `node:sqlite` |
| `pg` | [Sessions in Postgres](https://baileys.wiki/authentication/sql-auth-store.md#postgres) |
| `audio-decode` | The waveform of the voice notes you send |
| `ffmpeg` | Thumbnails for videos, and [voice notes](https://baileys.wiki/messaging/media-messages.md#voice-note) sent with `convertAudio`. It is a program on your system, not an npm package. |

### Image thumbnails

`sharp` is generally faster. `jimp` is written in JavaScript only, which makes it easier to install in restricted environments. The default `jimp` package can't read WebP, so use `sharp` if you have WebP pictures.

You need one of the two for `updateProfilePicture` and `newsletterUpdatePicture`. Without them, link previews are sent without an image.

### SQLite sessions

`useSqliteAuthState` comes with Baileys and stores the session in one SQLite file. It runs on any of these:

* **`better-sqlite3`**: install it with `npm install better-sqlite3`. Baileys uses it when it is installed. It does not run on Bun.
* **Node's built-in `node:sqlite`**: nothing to install. It works without a flag on Node 22.13+ and 23.4+. Node 22 prints an `ExperimentalWarning` when it loads. Baileys uses it when `better-sqlite3` can't be loaded.
* **Bun's built-in `bun:sqlite`**: nothing to install. On Bun, Baileys uses it by default.

To pick one yourself, pass `driver: 'better-sqlite3'`, `driver: 'node:sqlite'` or `driver: 'bun:sqlite'`. All three write the same database format, so you can switch later without migrating.

> [!NOTE]
>
> On Termux (Android), `better-sqlite3` usually fails to build. Skip it and use `node:sqlite` on a recent Node.js.

See [Save and restore sessions](https://baileys.wiki/authentication/session-management.md#sqlite-sessions) for how to use it.

### ffmpeg

Install it with your system's package manager:

```bash macOS theme={null}
brew install ffmpeg
```

```bash Ubuntu/Debian theme={null}
sudo apt-get install ffmpeg
```

```bash Windows theme={null}
winget install ffmpeg
```

## Use Baileys on Bun

Baileys runs on Bun 1.4.4 or newer from 7.3.0 on. The unit tests run on Bun for every change, and the published package is installed and loaded there.

Install it with `bun add baileys` and run your TypeScript file directly:

```bash theme={null}
bun run index.ts
```

Three things differ from Node.js:

* **Proxies.** Pass a Node agent such as `HttpsProxyAgent` or `SocksProxyAgent` as `agent` and `fetchAgent`. Bun replaces the `undici` package with its own version, which ignores proxies, so Baileys throws an error if you pass a `ProxyAgent` from it. See [`agent` and `fetchAgent`](https://baileys.wiki/concepts/socket-config#agent-and-fetchagent).
* **SQLite sessions.** `useSqliteAuthState` uses Bun's built-in `bun:sqlite`. `better-sqlite3` does not run on Bun.
* **Older versions.** Before 1.4.4, Bun ignores some WebSocket agents and would connect without your proxy. Baileys refuses to connect with an `agent` there.

## Try unreleased changes

Don't install Baileys from a GitHub URL. The repository is a monorepo since 7.1.0, and its root is not the `baileys` package. To try a fix before it is released, build it from source:

```bash theme={null}
git clone https://github.com/WhiskeySockets/Baileys
cd Baileys
corepack enable
pnpm install
pnpm build
```

Then run your script against `packages/baileys` in that checkout. Only the repository needs pnpm, your own project can use any package manager.

The `master` branch carries no stability guarantee. Use a released version in production.

## Related

* [Quickstart](https://baileys.wiki/quickstart.md): connect and send your first message
* [Run Baileys in production](https://baileys.wiki/production.md)


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.