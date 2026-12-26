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

# QR code

> Authenticate by scanning a QR code with the WhatsApp mobile app.

QR code authentication is the default way to link Baileys to your WhatsApp account. Baileys emits a QR string on the `connection.update` event, which you render however you like — to the terminal, to an image, or to your frontend. Open WhatsApp on your phone, navigate to **Linked Devices**, and scan the code to complete the link.

> [!WARNING]
>
> The `printQRInTerminal` socket option no longer prints anything. Listen for the `qr` field on the `connection.update` event and render the code yourself.

## Basic setup

**1. Install Baileys**

If you haven't already, add Baileys to your project. If you already have it as `@whiskeysockets/baileys`, keep that name and use it in the imports below.

```bash theme={null}
npm install baileys qrcode-terminal
```

**2. Create the socket and listen for the QR string**

The QR string is delivered through the `connection.update` event. Use a library like [`qrcode-terminal`](https://www.npmjs.com/package/qrcode-terminal) (or [`qrcode`](https://www.npmjs.com/package/qrcode) for image/canvas output) to render it.

```typescript theme={null}
import makeWASocket, { useMultiFileAuthState } from 'baileys'
import qrcode from 'qrcode-terminal'

const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys')
const sock = makeWASocket({ auth: state, autoConnect: false })

sock.ev.on('creds.update', saveCreds)

sock.ev.on('connection.update', ({ connection, qr }) => {
  if (qr) {
    qrcode.generate(qr, { small: true })
  }

  if (connection === 'open') {
    console.log('Connected to WhatsApp')
  }
})

await sock.connect()
```

In production, send the `qr` string to your frontend and render it there instead of in the terminal.

**3. Scan the QR code**

On your phone, open WhatsApp and go to **Settings → Linked Devices → Link a Device**. Point your camera at the rendered QR code.

Once scanned, WhatsApp **closes the connection** with `DisconnectReason.restartRequired` (515) so Baileys can come back with full credentials. That is expected. With `autoConnect: false`, Baileys reconnects by itself and `sock.connect()` resolves after that.

If nobody scans in time, the QR codes run out and `sock.connect()` rejects. Call it again to get new ones.

## Customizing the browser identity and receiving full history

The browser identity Baileys presents to WhatsApp affects how your client appears in **Linked Devices** and how much message history is delivered on first sync. Both options are configured via the socket — see [Configure the Baileys socket connection](https://baileys.wiki/concepts/socket-config.md) for the `Browsers` presets and the `syncFullHistory` flag.

## Keeping the connection alive

A socket created with `autoConnect: false` reconnects by itself after network and server errors. It stops when reconnecting can't help, so watch for those codes:

```typescript theme={null}
import { DisconnectReason } from 'baileys'
import { Boom } from '@hapi/boom'

sock.ev.on('connection.update', ({ connection, lastDisconnect }) => {
  if (connection !== 'close') return
  const statusCode = (lastDisconnect?.error as Boom)?.output?.statusCode

  if (statusCode === DisconnectReason.loggedOut) {
    console.log('Logged out. Delete the auth state and scan a new QR code.')
  } else if (statusCode === DisconnectReason.connectionReplaced) {
    console.log('Another client is using this session.')
  }
})
```

With `autoConnect: true`, the default, a closed socket is gone and you create a new one yourself. See [Connection lifecycle](https://baileys.wiki/concepts/connection.md) and the [full reconnect example](https://baileys.wiki/authentication/session-management.md#full-reconnect-example).

> [!NOTE]
>
> WhatsApp asks some accounts to confirm linking with a passkey. When this happens, Baileys emits `connection.update` with `passkeyRequired: true` and logs a warning. Baileys cannot complete the passkey handshake yet, so linking cannot finish on that connection.

> [!TIP]
>
> Keep the auth state between restarts so you only scan once. `useMultiFileAuthState` is fine while you develop. For production, see [Session management](https://baileys.wiki/authentication/session-management.md).


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.