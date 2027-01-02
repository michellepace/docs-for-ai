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

> Link an account by scanning a QR code with WhatsApp on the phone.

A QR code is the default way to link Baileys to a WhatsApp account. Baileys gives you the text of the code, and you show it however you like: in the terminal, as an image or in your own app.

## Show the code

```typescript theme={null}
import makeWASocket, { useSqliteAuthState } from 'baileys'
import qrcode from 'qrcode-terminal'

const { state, saveCreds } = await useSqliteAuthState({ dbPath: './session.db' })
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

The code arrives as `qr` in `connection.update`. Each code is valid for a short time, then a new one arrives, so always show the latest. This example needs [`qrcode-terminal`](https://www.npmjs.com/package/qrcode-terminal). To make an image, use [`qrcode`](https://www.npmjs.com/package/qrcode). In production, send the `qr` text to your frontend and draw it there.

> [!NOTE]
>
> The old `printQRInTerminal` option no longer prints anything.

## Scan the code

1. On the phone, open WhatsApp and go to **Settings → Linked devices → Link a device**.
2. Point the camera at the code.

WhatsApp then closes the connection with `DisconnectReason.restartRequired` (515), so Baileys can come back with its new credentials. That is expected. With `autoConnect: false`, Baileys reconnects by itself, and `sock.connect()` resolves after that. With `autoConnect: true`, you [create a new socket](https://baileys.wiki/concepts/connection.md#reconnect-with-your-own-code).

If nobody scans in time, the codes run out and `sock.connect()` rejects. Call it again to get new ones.

## Good to know

* **Save the session**, so you only scan once. See [Session management](https://baileys.wiki/authentication/session-management.md).
* **No code appears** when the saved session is already linked.
* **The name in Linked devices**, and how much history the phone sends, depend on the [`browser`](https://baileys.wiki/concepts/socket-config#browser) option. Set it before you link.
* **Passkeys**: WhatsApp asks some accounts to confirm the link with a passkey, which Baileys can't do yet. See [Passkey prompts](https://baileys.wiki/concepts/connection.md#passkey-prompts).

## Related

* [Pairing code](https://baileys.wiki/authentication/pairing-code.md): link without scanning
* [Connection lifecycle](https://baileys.wiki/concepts/connection.md): what happens after linking, and every close code


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.