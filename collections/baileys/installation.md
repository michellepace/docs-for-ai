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

> Install Baileys from npm, test unreleased changes, and add optional peer dependencies.

Baileys is published to npm as `baileys`. You can install it with npm, yarn, pnpm, or any other Node.js package manager. This page covers the stable release, how to test changes that are not released yet, and the optional peer dependencies that unlock additional features.

## Requirements

You need **Node.js 20.0.0 or later**, or **Bun 1.4.4 or later** from Baileys 7.3.0 on (see [Use Baileys on Bun](#use-baileys-on-bun)). On Node.js, Baileys enforces this through a `preinstall` check — installation will fail with a clear error message if your Node.js version is too old.

Verify your version before installing:

```bash theme={null}
node --version
```

## Install the stable release

The stable release is the recommended starting point for new projects.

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

> [!NOTE]
>
> Every release is also published as `@whiskeysockets/baileys`, with the same code and version. Projects that already use that name can keep it. Install only one of the two. The examples in this documentation import from `baileys`, so change the import if you installed the other one.

## Test unreleased changes

Do not install Baileys from a GitHub URL. Since 7.1.0 the repository is a pnpm monorepo, and its root is not the `baileys` package. To try a fix before it is released, build it from source:

```bash theme={null}
git clone https://github.com/WhiskeySockets/Baileys
cd Baileys
corepack enable
pnpm install
pnpm build
```

Then run your script against `packages/baileys` in that checkout. The `master` branch carries no stability guarantee, so use a released version in production.

> [!NOTE]
>
> Only contributors to the Baileys repository need pnpm. Use any package manager in your own project.

## Import Baileys in your project

After installing, import the default export in your TypeScript or JavaScript file:

```typescript theme={null}
import makeWASocket from 'baileys'
```

You can also import named exports alongside the default:

```typescript theme={null}
import makeWASocket, { useMultiFileAuthState, DisconnectReason } from 'baileys'
```

## Use Baileys on Bun

Baileys 7.3.0 and later runs on Bun 1.4.4 or newer. The unit tests run on Bun for every change, and the published package is installed and loaded there.

Install it with `bun add baileys` and run your TypeScript file directly:

```bash theme={null}
bun run index.ts
```

Three things differ from Node.js:

* **Proxies.** Pass a Node agent such as `HttpsProxyAgent` or `SocksProxyAgent` as `agent` and `fetchAgent`. Bun replaces the `undici` package with its own version, which ignores proxies, so Baileys throws an error if you pass a `ProxyAgent` from it. See [`agent` and `fetchAgent`](https://baileys.wiki/concepts/socket-config#agent-and-fetchagent).
* **SQLite sessions.** `useSqliteAuthState` uses Bun's built-in `bun:sqlite`. `better-sqlite3` does not run on Bun.
* **Older versions.** Before 1.4.4, Bun ignores some WebSocket agents and would connect without your proxy. Baileys refuses to connect with an `agent` there.

## Optional peer dependencies

Baileys has several optional peer dependencies that enable additional functionality. Install only the ones you need.

### Image and sticker thumbnails

Install `jimp` or `sharp` to generate thumbnails automatically when sending images and to update profile pictures with `updateProfilePicture`.

Updating a newsletter's picture with `newsletterUpdatePicture` also requires `jimp` or `sharp`.

```bash jimp theme={null}
npm install jimp
```

```bash sharp theme={null}
npm install sharp
```

`sharp` is generally faster for production workloads. `jimp` is a pure JavaScript implementation with no native bindings, which makes it easier to install in restricted environments.

The default `jimp` package does not decode WebP. Use `sharp` to generate thumbnails or update profile and newsletter pictures from WebP input.

### SQLite sessions

`useSqliteAuthState`, the bundled alternative to `useMultiFileAuthState`, stores sessions in SQLite. It runs on any of these:

* **`better-sqlite3`**: install it with `npm install better-sqlite3`. Baileys uses it when it is installed. It does not run on Bun.
* **Node's built-in `node:sqlite`**: nothing to install. It works without a flag on Node 22.13+ and 23.4+. Node 22 prints an `ExperimentalWarning` when it loads. Baileys uses it when `better-sqlite3` can't be loaded.
* **Bun's built-in `bun:sqlite`**: nothing to install. On Bun, Baileys uses it by default.

To pick one yourself, pass `driver: 'better-sqlite3'`, `driver: 'node:sqlite'` or `driver: 'bun:sqlite'`. All three write the same database format, so you can switch later without migrating.

> [!NOTE]
>
> On Termux (Android), `better-sqlite3` usually fails to build. Skip it and use `node:sqlite` on a recent Node.js.

See [Run Baileys in production](https://baileys.wiki/production.md#store-the-session-in-a-database) for when to use it.

### Link previews

To generate rich link previews when sending URLs, install `link-preview-js`:

```bash theme={null}
npm install link-preview-js
```

Install `sharp` or `jimp` too, or previews are sent without an image. For large images, turn on [`generateHighQualityLinkPreview`](https://baileys.wiki/concepts/socket-config#generatehighqualitylinkpreview).

### Video thumbnails

Thumbnail generation for video messages requires `ffmpeg` to be installed as a system dependency. Install it through your operating system's package manager:

```bash macOS theme={null}
brew install ffmpeg
```

```bash Ubuntu/Debian theme={null}
sudo apt-get install ffmpeg
```

```bash Windows theme={null}
winget install ffmpeg
```

### Audio decode

Install `audio-decode` to have Baileys draw the waveform of the voice notes you send:

```bash theme={null}
npm install audio-decode
```

## Summary of peer dependencies

| Package | Purpose | Required |
| - | - | - |
| `jimp` | Automatic image thumbnails, large link preview images, and updates to profile and newsletter pictures | No |
| `sharp` | Automatic image thumbnails, large link preview images, and updates to profile and newsletter pictures, including WebP input | No |
| `better-sqlite3` | Session storage with `useSqliteAuthState`. Optional on Node 22.13+, which has the built-in `node:sqlite` | No |
| `link-preview-js` | Rich link previews in text messages | No |
| `ffmpeg` | Thumbnails for video messages, and voice notes sent with `convertAudio` | No |
| `audio-decode` | Waveforms for the voice notes you send | No |

> [!TIP]
>
> For most projects, start without any peer dependencies. Add `jimp` or `sharp` when you need image thumbnails or profile-picture updates, `link-preview-js` when you want URL previews, and `better-sqlite3` when you store sessions in SQLite on a Node.js version without `node:sqlite`.

## Next steps

> [card] [Quick start](https://baileys.wiki/quickstart.md)
>
> Connect to WhatsApp and send your first message.

> [card] [Authentication](https://baileys.wiki/authentication/qr-code.md)
>
> Link your WhatsApp account with a QR code or pairing code.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.