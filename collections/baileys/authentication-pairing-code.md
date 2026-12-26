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

# Pairing code

> Link without scanning — enter an 8-character code on the phone instead.

Pairing code authentication lets you link Baileys to WhatsApp using an 8-character code instead of a QR code. This is useful in headless environments where displaying a QR code is inconvenient, or when you want to link a device by entering a code on your phone manually.

> [!WARNING]
>
> Pairing code is a method to connect WhatsApp Web without scanning a QR code. It is **not** the Mobile API. You can only link one device per phone number using this method. See the [WhatsApp FAQ](https://faq.whatsapp.com/1324084875126592) for details.

## Setup

**1. Create the socket**

Create the socket with an auth state, as you would for a QR code. `autoConnect: false` lets Baileys reconnect by itself, which pairing needs.

```typescript theme={null}
import makeWASocket, { useMultiFileAuthState } from 'baileys'

const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys')
const sock = makeWASocket({ auth: state, autoConnect: false })

sock.ev.on('creds.update', saveCreds)
```

> [!NOTE]
>
> Don't show the QR code while you pair by code. Its `qr` update only tells you that WhatsApp is ready for the request.

**2. Request a pairing code**

Wait for the first `qr` update, then call `requestPairingCode`. Before that, the socket isn't ready. When the saved session is already linked, there is no `qr` update, so no code is requested.

The phone number has the country code and digits only. Leave out `+`, `(`, `)`, `-` and spaces.

```typescript theme={null}
let requested = false

sock.ev.on('connection.update', async ({ qr }) => {
  if (!qr || requested) return
  requested = true

  try {
    const code = await sock.requestPairingCode('15551234567')
    console.log(`Pairing code: ${code}`)
  } catch (error) {
    requested = false // try again with the next qr
    console.error('Could not request a pairing code:', error)
  }
})

await sock.connect()
```

The returned `code` has 8 letters and digits. To choose it yourself, pass it as the second argument. It must have exactly 8 characters:

```typescript theme={null}
const code = await sock.requestPairingCode('15551234567', 'ABCD1234')
```

`requestPairingCode` waits for WhatsApp to accept the request. If WhatsApp refuses it (for example with `bad-request` or `rate-overlimit`), the promise rejects with the server error instead of returning a code that cannot link, and the phone number it saved in `creds.me` is cleared again. Catch the error so it does not become an unhandled rejection.

**3. Enter the code on your phone**

On your phone, open WhatsApp and go to **Settings → Linked Devices → Link a Device**. Select **Link with phone number instead** and enter the code from your terminal.

Once you confirm on the phone, WhatsApp closes the connection with `DisconnectReason.restartRequired` (515). Baileys reconnects with the new credentials, and then `connection.update` fires with `connection: 'open'`. With `autoConnect: true`, you have to [create a new socket](https://baileys.wiki/authentication/session-management.md#full-reconnect-example) after the 515.

## Phone number format

The phone number you pass to `requestPairingCode` must follow these rules:

* Include the country code (e.g., `1` for the US, `44` for the UK)
* Use digits only — no `+`, `(`, `)`, or `-` characters
* Do not include spaces

```typescript Correct theme={null}
await sock.requestPairingCode('15551234567')  // US number
await sock.requestPairingCode('447911123456') // UK number
```

```typescript Incorrect theme={null}
await sock.requestPairingCode('+1 (555) 123-4567') // will fail
await sock.requestPairingCode('555-123-4567')      // will fail
```

## Complete example

This script asks for the phone number the first time, links the device, and connects without a code on later runs.

```typescript theme={null}
import makeWASocket, { useMultiFileAuthState } from 'baileys'
import { createInterface } from 'readline/promises'

async function main() {
  const { state, saveCreds } = await useMultiFileAuthState('auth_info_baileys')

  let number = ''
  if (!state.creds.account) {
    // this session isn't linked to a phone yet
    const rl = createInterface({ input: process.stdin, output: process.stdout })
    number = await rl.question('Enter your phone number (digits only, with country code):\n')
    rl.close()
  }

  const sock = makeWASocket({ auth: state, autoConnect: false })
  sock.ev.on('creds.update', saveCreds)

  let requested = false
  sock.ev.on('connection.update', async ({ qr }) => {
    if (!qr || requested) return
    requested = true

    try {
      const code = await sock.requestPairingCode(number)
      console.log(`Pairing code: ${code}`)
    } catch (error) {
      requested = false // try again with the next qr
      console.error('Could not request a pairing code:', error)
    }
  })

  await sock.connect()
  console.log('Connected to WhatsApp')
}

main().catch(error => console.error('Could not connect:', error))
```

> [!NOTE]
>
> WhatsApp asks some accounts to confirm linking with a passkey. When this happens, Baileys emits `connection.update` with `passkeyRequired: true` and logs a warning. Baileys cannot complete the passkey handshake yet, so linking cannot finish on that connection.

> [!TIP]
>
> Keep the auth state between restarts so you only need the code once. `useMultiFileAuthState` is fine while you develop. For production, see [Session management](https://baileys.wiki/authentication/session-management.md).


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.