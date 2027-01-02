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

# Quickstart

> Build a bot that answers your first message, in one file.

In a few minutes you have a bot on your own WhatsApp account that answers "ping" with "pong". You need Node.js 20 or later and a phone with WhatsApp.

## Build the bot

**1. Install Baileys**

In an empty folder, install Baileys and `qrcode-terminal`, which draws the QR code:

```bash npm theme={null}
npm install baileys qrcode-terminal
```

```bash yarn theme={null}
yarn add baileys qrcode-terminal
```

```bash pnpm theme={null}
pnpm add baileys qrcode-terminal
```

```bash bun theme={null}
bun add baileys qrcode-terminal
```

The bot saves its session in SQLite, which Bun and Node.js 22.13 or later include (on Node.js 23, from 23.4). On other versions, install [`better-sqlite3`](https://baileys.wiki/installation#sqlite-sessions) too.

**2. Write the bot**

Save this as `bot.mts`:

```typescript bot.mts theme={null}
import makeWASocket, { isLidUser, isPnUser, normalizeMessageContent, useSqliteAuthState } from 'baileys'
import qrcode from 'qrcode-terminal'

const { state, saveCreds } = await useSqliteAuthState({ dbPath: './session.db' })
const sock = makeWASocket({ auth: state, autoConnect: false })

sock.ev.on('creds.update', saveCreds)

sock.ev.on('connection.update', ({ qr }) => {
    if (qr) qrcode.generate(qr, { small: true })
})

sock.ev.on('messages.upsert', async ({ messages, type }) => {
    if (type !== 'notify') return

    for (const message of messages) {
        const jid = message.key.remoteJid!
        const isDirectChat = isPnUser(jid) || isLidUser(jid)
        if (!isDirectChat || message.key.fromMe) continue

        const content = normalizeMessageContent(message.message)
        const text = content?.conversation ?? content?.extendedTextMessage?.text
        if (text?.toLowerCase() !== 'ping') continue

        await sock.sendMessage(jid, { text: 'pong' }).catch(console.error)
    }
})

await sock.connect()
console.log('Connected as', sock.user?.id)
```

**3. Run it and link your phone**

```bash theme={null}
npx tsx bot.mts
```

A QR code appears. On your phone, open WhatsApp, go to **Settings → Linked devices → Link a device** and scan it. The terminal says `Connected as` and your ID.

**4. Say ping**

Send "ping" to this account from another phone. The bot answers "pong".

Stop the bot with `Ctrl+C` and start it again: it connects without a new QR code.

> [!WARNING]
>
> The file `session.db` now holds your session. Anyone who has it can read and send messages as you. Add `session.db*` to `.gitignore`, because SQLite keeps recent changes in files next to it, and never share them.

## What the code does

**It saves the session.** `useSqliteAuthState` keeps the credentials and keys in `session.db`. It saves the keys by itself. The credentials change too, so `saveCreds` runs on every `creds.update`. See [Session management](https://baileys.wiki/authentication/session-management.md).

**It keeps one socket.** With `autoConnect: false`, nothing happens until `sock.connect()`, so your listeners are ready before the first event. `connect()` resolves when you are logged in, also when you had to scan a code first. After that, the socket reconnects by itself. It stops only when that can't help, for example because you removed the linked device on the phone. Then delete `session.db` and the files next to it, and link again. See [Connection lifecycle](https://baileys.wiki/concepts/connection.md).

**It picks the messages to answer.** `messages.upsert` brings everything that arrives, so the bot skips:

| Check | Skips |
| - | - |
| `type !== 'notify'` | Older messages, and the ones this socket sent |
| `isDirectChat` | Groups, Status and channels |
| `message.key.fromMe` | Your own messages, so the bot never answers itself |
| `text` | Everything that isn't text |

`normalizeMessageContent` removes wrappers, such as the one in chats with disappearing messages. [Receive messages](https://baileys.wiki/messaging/receiving-messages.md) explains the rest.

**It survives a failed send.** Without the `.catch()`, one failed send would end the process. See [Handle errors in listeners](https://baileys.wiki/concepts/events.md#handle-errors-in-listeners).

## Change the answer

Replace the line with `pong`, or add to it:

```typescript theme={null}
// answer as a reply to the message
await sock.sendMessage(jid, { text: 'pong' }, { quoted: message })

// react to it
await sock.sendMessage(jid, { react: { text: '🏓', key: message.key } })

// show "typing…" first
await sock.sendPresenceUpdate('composing', jid)

// send a photo
await sock.sendMessage(jid, { image: { url: './table.jpg' }, caption: 'pong' })
```

The [example in the repository](https://github.com/WhiskeySockets/Baileys/blob/master/packages/baileys/Example/example.ts) goes further. It has commands, a pairing code, its own reconnect policy and a clean shutdown.

## Next steps

> [card] [Send messages](https://baileys.wiki/messaging/sending-messages.md)
>
> Text, replies, mentions, media, polls and more.

> [card] [How Baileys works](https://baileys.wiki/concepts/how-it-works.md)
>
> Linked devices, keys, IDs and events, explained once.

> [card] [Pairing code](https://baileys.wiki/authentication/pairing-code.md)
>
> Link with an 8-character code instead of a QR code.

> [card] [Run Baileys in production](https://baileys.wiki/production.md)
>
> What to change before real users depend on your bot.

> [card] [Voice and video calls](https://baileys.wiki/calls/overview.md)
>
> Answer and place calls from the same socket.

> [card] [API reference](https://baileys.wiki/api-reference/overview.md)
>
> Every method, option and event.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.