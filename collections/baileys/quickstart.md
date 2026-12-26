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

> Connect, persist a session, and send your first message in a few minutes.

This guide walks you through creating a minimal Baileys application that connects to WhatsApp, persists your session, listens for incoming messages, and answers "ping" with "pong". By the end you will have a working bot you can extend with your own logic.

> [!NOTE]
>
> Baileys is an unofficial library and is not affiliated with WhatsApp. Use it responsibly and in accordance with WhatsApp's Terms of Service. The maintainers do not condone bulk messaging, spam, or stalkerware.

## Complete example

The steps below build up to this complete working script. You can use it as a starting point for your own project.

```typescript theme={null}
import makeWASocket, {
    DisconnectReason,
    isLidUser,
    isPnUser,
    normalizeMessageContent,
    useMultiFileAuthState
} from 'baileys'
import { Boom } from '@hapi/boom'
import qrcode from 'qrcode-terminal'

async function main() {
    const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys')

    const sock = makeWASocket({
        auth: state,
        autoConnect: false
    })

    sock.ev.on('creds.update', saveCreds)

    sock.ev.on('connection.update', ({ connection, lastDisconnect, qr }) => {
        if (qr) {
            qrcode.generate(qr, { small: true })
        }
        if (connection === 'open') {
            console.log('opened connection')
        } else if (connection === 'close') {
            const statusCode = (lastDisconnect?.error as Boom)?.output?.statusCode
            console.log('connection closed:', statusCode, lastDisconnect?.error?.message)
            if (statusCode === DisconnectReason.loggedOut) {
                console.log('Logged out. Delete auth_info_baileys and run this again to pair.')
            }
        }
    })

    sock.ev.on('messages.upsert', async ({ messages, type }) => {
        if (type !== 'notify') return
        for (const m of messages) {
            const jid = m.key.remoteJid
            const isDirectChat = !!jid && (isPnUser(jid) || isLidUser(jid))
            if (!isDirectChat || m.key.fromMe) continue

            // removes wrappers, such as the one in chats with disappearing messages
            const content = normalizeMessageContent(m.message)
            const text = content?.conversation ?? content?.extendedTextMessage?.text
            if (text?.toLowerCase() !== 'ping') continue

            try {
                await sock.sendMessage(jid, { text: 'pong' })
            } catch (error) {
                console.error('could not reply:', error)
            }
        }
    })

    await sock.connect()
}

main().catch(error => console.error('could not connect:', error))
```

***

## Step-by-step walkthrough

**1. Install Baileys**

Add Baileys, `@hapi/boom` to read disconnect codes, and `qrcode-terminal` to print the QR code.

```bash npm theme={null}
npm install baileys @hapi/boom qrcode-terminal
```

```bash yarn theme={null}
yarn add baileys @hapi/boom qrcode-terminal
```

Make sure you are running **Node.js 20.0.0 or later**. Installation will fail otherwise.

**2. Set up auth state**

Baileys requires an auth state object to manage your session credentials and Signal Protocol keys. The built-in `useMultiFileAuthState` utility saves everything to a local folder.

```typescript theme={null}
import makeWASocket, { useMultiFileAuthState } from 'baileys'

const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys')
```

`state` holds the current credentials and keys. `saveCreds` is a callback you will pass to the `creds.update` event so the session is written to disk whenever it changes.

> [!TIP]
>
> The folder name (`auth_info_baileys` in this example) can be any path you choose. Store it outside your source tree and add it to `.gitignore` — it contains long-lived cryptographic keys for your WhatsApp account.

**3. Create the socket**

Create a socket by calling `makeWASocket` with your auth state. Listen for the `qr` field on `connection.update` and render it yourself. `autoConnect: false` creates the socket without connecting, and lets Baileys reconnect it later.

```typescript theme={null}
import qrcode from 'qrcode-terminal'

const sock = makeWASocket({
    auth: state,
    autoConnect: false
})

sock.ev.on('connection.update', ({ qr }) => {
    if (qr) qrcode.generate(qr, { small: true })
})
```

> [!NOTE]
>
> When you run this for the first time, a QR code appears in your terminal. Open WhatsApp on your phone, go to **Settings → Linked devices → Link a device**, and scan the code. On subsequent runs, the saved credentials are reused and no QR code is shown.

**4. Save credentials on update**

Register the `saveCreds` callback on the `creds.update` event. Baileys calls this whenever your session credentials change — for example, after the initial QR scan or after Signal session keys rotate.

```typescript theme={null}
sock.ev.on('creds.update', saveCreds)
```

Do this before you connect, because the login itself changes the credentials. If you skip this step, your session will not be saved and you will need to scan the QR code again on every restart.

**5. Listen for incoming messages**

The `messages.upsert` event fires whenever new messages arrive. Iterate over `event.messages` to handle each one.

```typescript theme={null}
import { isLidUser, isPnUser, normalizeMessageContent } from 'baileys'

sock.ev.on('messages.upsert', async ({ messages, type }) => {
    if (type !== 'notify') return
    for (const m of messages) {
        const jid = m.key.remoteJid
        const isDirectChat = !!jid && (isPnUser(jid) || isLidUser(jid))
        if (!isDirectChat || m.key.fromMe) continue

        // removes wrappers, such as the one in chats with disappearing messages
        const content = normalizeMessageContent(m.message)
        const text = content?.conversation ?? content?.extendedTextMessage?.text
        if (text?.toLowerCase() !== 'ping') continue

        try {
            await sock.sendMessage(jid, { text: 'pong' })
        } catch (error) {
            console.error('could not reply:', error)
        }
    }
})
```

The checks matter, because `messages.upsert` also brings Status updates, group messages, reactions and changes to old messages:

* `type !== 'notify'` skips messages from the history.
* `isDirectChat` skips groups, Status and channels.
* `m.key.fromMe` skips your own messages, so the bot does not answer itself.
* Reading `text` skips everything that isn't text, including [placeholders](https://baileys.wiki/concepts/events.md#unavailable-placeholders) for messages that have no content yet.

Keep the `try`/`catch`. A failed send in an async listener is an unhandled rejection, and Node.js exits on those. See [Handle errors in listeners](https://baileys.wiki/concepts/events.md#handle-errors-in-listeners).

`m.key.remoteJid` is the WhatsApp ID (JID) of the chat the message came from — a phone number for individual chats, or a group ID for group chats. Pass it as the first argument to `sock.sendMessage` to reply.

**6. Handle connection updates and connect**

Listen to `connection.update` to see when the connection opens or closes, then call `sock.connect()`. Connect last, after you have registered every listener, so you don't miss events. `connect()` resolves once you are logged in, also when you had to scan the QR code first.

```typescript theme={null}
import { DisconnectReason } from 'baileys'
import { Boom } from '@hapi/boom'

sock.ev.on('connection.update', ({ connection, lastDisconnect }) => {
    if (connection === 'open') {
        console.log('opened connection')
    } else if (connection === 'close') {
        const statusCode = (lastDisconnect?.error as Boom)?.output?.statusCode
        console.log('connection closed:', statusCode, lastDisconnect?.error?.message)
        if (statusCode === DisconnectReason.loggedOut) {
            console.log('Logged out. Delete auth_info_baileys and run this again to pair.')
        }
    }
})

await sock.connect()
```

With `autoConnect: false` you don't need reconnect code. Baileys reconnects at once after pairing, waits longer between attempts after a network or server error, and stops when reconnecting can't help: you were logged out, or another client uses the same session. See [Reconnect policy](https://baileys.wiki/concepts/connection.md#reconnect-policy).

`DisconnectReason.loggedOut` means your session was revoked, for example because you removed the linked device in the WhatsApp app. Delete the auth folder and scan a new QR code.

## What's next

Now that you have a working connection, explore the rest of the documentation to learn what Baileys can do:

> [card] [Authentication](https://baileys.wiki/authentication/qr-code.md)
>
> Use a pairing code instead of a QR code, or learn how to manage sessions in a database.

> [card] [Sending messages](https://baileys.wiki/messaging/sending-messages.md)
>
> Send text, images, video, audio, polls, reactions, and more.

> [card] [Events](https://baileys.wiki/concepts/events.md)
>
> See the full list of events Baileys emits and what data each one carries.

> [card] [Groups](https://baileys.wiki/features/groups.md)
>
> Create and manage groups, handle join requests, and configure ephemeral messages.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.