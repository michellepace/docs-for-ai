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

> Link an account by typing an 8-character code on the phone.

With a pairing code you link Baileys by typing 8 characters on the phone. Use it when you can't show a QR code, or when the person links from the same phone they are reading on.

It creates the same linked device as a [QR code](https://baileys.wiki/authentication/qr-code.md). It is not the Mobile API. You can only link one device per phone number with this method. See the [WhatsApp FAQ](https://faq.whatsapp.com/1324084875126592).

## Request a code

This script asks for the phone number the first time, links the device, and connects without a code after that:

```typescript theme={null}
import makeWASocket, { useSqliteAuthState } from 'baileys'
import { createInterface } from 'readline/promises'

async function main() {
  const { state, saveCreds } = await useSqliteAuthState({ dbPath: './session.db' })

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

Wait for the first `qr` update before you call `requestPairingCode`. It tells you that WhatsApp is ready for the request, so don't show the QR code itself. When the saved session is already linked, there is no `qr` update and no code is requested.

### Phone number format

Pass the country code and the number, digits only. Leave out `+`, `(`, `)`, `-` and spaces:

```typescript theme={null}
await sock.requestPairingCode('15551234567') // US number
await sock.requestPairingCode('447911123456') // UK number

await sock.requestPairingCode('+1 (555) 123-4567') // fails
```

### Choose the code yourself

The code has 8 letters and digits. To choose it, pass it as the second argument. It must have exactly 8 characters:

```typescript theme={null}
const code = await sock.requestPairingCode('15551234567', 'ABCD1234')
```

## Enter the code

1. On the phone, open WhatsApp and go to **Settings → Linked devices → Link a device**.
2. Select **Link with phone number instead** and enter the code.

WhatsApp then closes the connection with `DisconnectReason.restartRequired` (515). Baileys reconnects with the new credentials, and `connection.update` reports `connection: 'open'`. With `autoConnect: true`, you [create a new socket](https://baileys.wiki/concepts/connection.md#reconnect-with-your-own-code) after the 515.

## Good to know

* **Refused requests**: `requestPairingCode` waits until WhatsApp accepts the request. If WhatsApp refuses it, for example with `bad-request` or `rate-overlimit`, the promise rejects with the server error, and the phone number it saved in `creds.me` is cleared again. Catch the error, or it becomes an unhandled rejection.
* **Save the session**, so you only need the code once. See [Session management](https://baileys.wiki/authentication/session-management.md).
* **Passkeys**: WhatsApp asks some accounts to confirm the link with a passkey, which Baileys can't do yet. See [Passkey prompts](https://baileys.wiki/concepts/connection.md#passkey-prompts).

## Related

* [QR code](https://baileys.wiki/authentication/qr-code.md): the default way to link
* [Connection lifecycle](https://baileys.wiki/concepts/connection.md): what happens after linking, and every close code


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.