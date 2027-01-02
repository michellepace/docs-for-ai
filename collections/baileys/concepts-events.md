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

# Events

> Listen to what happens in the account, handle errors, and know the order at startup.

Baileys tells you what happens through `sock.ev`: messages, connection changes, groups, contacts and more. Every event has a typed payload, so your editor knows what you get. The [event reference](https://baileys.wiki/concepts/event-reference.md) lists them all.

## Listen to an event

`sock.ev.on` adds a listener and `sock.ev.off` removes it:

```typescript theme={null}
import type { BaileysEventMap } from 'baileys'

const handler = ({ messages, type }: BaileysEventMap['messages.upsert']) => {
  console.log(`Received ${messages.length} message(s) of type "${type}"`)
}

sock.ev.on('messages.upsert', handler)
sock.ev.off('messages.upsert', handler) // needs the same function
```

Add your listeners before you connect, and only once per socket. Registering the same one twice runs it twice.

## Handle several events together

When a lot arrives at once, for example after a reconnect, Baileys collects events for a moment and releases them together. With `sock.ev.process` your handler gets a few calls with many messages and chat updates each, instead of one call for every single event. You can also handle them in the order you need:

```typescript theme={null}
sock.ev.process(async (events) => {
  const update = events['connection.update']
  if (update?.connection === 'close') {
    const statusCode = (update.lastDisconnect?.error as Boom)?.output?.statusCode
    console.log('connection closed:', statusCode)
  }

  if (events['creds.update']) {
    await saveCreds()
  }

  if (events['messages.upsert']) {
    const { messages, type } = events['messages.upsert']
    if (type === 'notify') {
      for (const msg of messages) {
        console.log('new message from', msg.key.remoteJid)
      }
    }
  }
})
```

`ev.process` returns a function that removes the handler:

```typescript theme={null}
const stop = sock.ev.process(events => {
  // ...
})

stop()
```

## Handle errors in listeners

Baileys doesn't wait for your listeners and doesn't catch their errors. When an `async` listener throws, Node.js reports an unhandled rejection and ends the process. Catch errors inside the listener, per message, so one bad message doesn't stop the rest:

```typescript theme={null}
sock.ev.on('messages.upsert', async ({ messages, type }) => {
  if (type !== 'notify') return

  for (const msg of messages) {
    try {
      await handleMessage(msg)
    } catch (error) {
      console.error('could not handle', msg.key.id, error)
    }
  }
})
```

This applies to `ev.on` and `ev.process` alike.

### Errors from the socket

The socket's own methods reject with a `Boom` error. Its status code tells you whether trying again makes sense:

```typescript theme={null}
import { DisconnectReason } from 'baileys'
import { Boom } from '@hapi/boom'

try {
  await sock.sendMessage(jid, { text: 'hi' })
} catch (error) {
  const statusCode = error instanceof Boom ? error.output.statusCode : undefined
  if (statusCode === DisconnectReason.connectionClosed || statusCode === DisconnectReason.timedOut) {
    // the connection dropped or WhatsApp did not answer: try again once connected
  } else {
    throw error
  }
}
```

## Order on the first connection

**1. connection.update: connecting**

The socket opens the connection. `connection` is `'connecting'`.

**2. connection.update: QR code or open**

If the account isn't linked yet, `qr` holds the code to scan. Once you are logged in, `connection` becomes `'open'`.

**3. messaging-history.set, several times**

The phone sends past chats and messages in chunks. Save them here. How much you get depends on [your options](https://baileys.wiki/concepts/history-sync.md#get-the-full-history).

**4. connection.update: receivedPendingNotifications**

`receivedPendingNotifications` becomes `true` once WhatsApp has delivered everything that arrived while you were offline. On the first connection this can come before the history.

**5. Live events**

From here on, `messages.upsert`, `chats.update` and all other events fire as things happen.

## Related

* [Event reference](https://baileys.wiki/concepts/event-reference.md): every event and its payload
* [Receive messages](https://baileys.wiki/messaging/receiving-messages.md): the event you need most
* [Store chats and messages](https://baileys.wiki/concepts/data-store.md): save what the events bring


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.