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

# History sync

> Receive prior chats and contacts, and pull more history on demand.

When you link a device, your phone sends it the existing chats, contacts and messages in chunks. Baileys downloads them and emits each chunk as `messaging-history.set`. This happens after linking, not on every connection, so save what you get.

## Handling the history payload

```ts theme={null}
sock.ev.on('messaging-history.set', async ({ chats, contacts, messages, lidPnMappings, syncType }) => {
  await saveChats(chats)
  await saveContacts(contacts)
  await saveMessages(messages)
  await saveLidMappings(lidPnMappings ?? [])
  console.log('stored history of type', syncType)
})
```

Merge each chunk into your store. The same chat or message can come more than once.

| Field | Meaning |
| - | - |
| `chats`, `contacts`, `messages` | The data of this chunk. The messages are not in a guaranteed order, so sort them by `messageTimestamp` if you need one. |
| `syncType` | A `proto.HistorySync.HistorySyncType`, such as `INITIAL_BOOTSTRAP`, `RECENT`, `FULL` or `ON_DEMAND` |
| `lidPnMappings` | Phone numbers and their [LIDs](https://baileys.wiki/concepts/jids.md#pnjid--lidjid-resolution). These don't fire `lid-mapping.update`. |
| `pastParticipants` | People who left your groups |
| `progress` | 0 to 100 |
| `isLatest` | `true` for the first conversation chunk of the sync |
| `chunkOrder` | The number of the chunk |
| `peerDataRequestSessionId` | The request this chunk answers. See [On-demand history sync](#on-demand-history-sync). |

Every field after `messages` can be missing. The [data store guide](https://baileys.wiki/concepts/data-store.md) shows where to keep all this.

## Requesting full history

By default you get the recent history. For all of it, set these three options before you link the device:

```ts theme={null}
import makeWASocket, { Browsers } from 'baileys'

const sock = makeWASocket({
  auth: state,
  browser: Browsers.macOS('Desktop'),
  syncFullHistory: true,
  shouldSyncHistoryMessage: () => true,
})
```

* `Browsers.macOS('Desktop')` makes WhatsApp treat you as a desktop app, which gets more history than a browser.
* `syncFullHistory` asks the phone for the full history. It is `true` by default.
* `shouldSyncHistoryMessage` decides which chunks Baileys downloads. The default skips `FULL` chunks, so without this option the full history is thrown away.

> [!NOTE]
>
> Full history makes the first start much slower and uses more memory on large accounts.

## Getting less history

Return `false` from `shouldSyncHistoryMessage` for the types you don't need. This skips old messages, but keeps the small first chunks with your chats and names:

```ts theme={null}
import makeWASocket, { proto } from 'baileys'

const { RECENT, FULL } = proto.HistorySync.HistorySyncType

const sock = makeWASocket({
  auth: state,
  syncFullHistory: false,
  shouldSyncHistoryMessage: ({ syncType }) => syncType !== RECENT && syncType !== FULL,
})
```

> [!WARNING]
>
> Don't return `false` for every type. The history also carries the first LID mappings, and without them sessions can fail. Baileys logs a warning when you do this.

You don't lose contacts, labels and chat settings by skipping history. They come from [app state](https://baileys.wiki/concepts/app-state.md), which Baileys then syncs in the background.

## Following the progress

`messaging-history.status` tells you when a phase ends:

```ts theme={null}
import { proto } from 'baileys'

sock.ev.on('messaging-history.status', ({ syncType, status, explicit }) => {
  if (syncType === proto.HistorySync.HistorySyncType.RECENT) {
    console.log(status === 'complete' ? 'recent history is done' : 'no new history for 2 minutes', { explicit })
  }
})
```

* `INITIAL_BOOTSTRAP` reports `complete` when its chunk is announced.
* `RECENT` reports `complete` at 100% progress. If no new chunk comes for 2 minutes, it reports `paused` with `explicit: false`.

Other types send no status. The event comes before the chunk is downloaded, so wait for `messaging-history.set` before you read the data.

## On-demand history sync

You can ask the phone for older messages of a chat at any time:

```ts theme={null}
import { toNumber, type WAMessage } from 'baileys'

/** asks the phone for up to 50 messages before `oldest`, the oldest message you have of the chat */
async function loadOlder(oldest: WAMessage) {
  const requestId = await sock.fetchMessageHistory(
    50,
    oldest.key,
    toNumber(oldest.messageTimestamp) * 1000 // in milliseconds
  )

  return requestId
}

sock.ev.on('messaging-history.set', ({ messages, peerDataRequestSessionId }) => {
  if (peerDataRequestSessionId) {
    console.log(messages.length, 'older messages for request', peerDataRequestSessionId)
  }
})
```

`fetchMessageHistory` resolves with the ID of the request, not with messages. The messages arrive later in `messaging-history.set` with the sync type `ON_DEMAND`, and `peerDataRequestSessionId` is that ID when the phone includes it. Ask again with the oldest message you received to go further back.

To get the most recent chats with their latest messages, for example after a long time offline, use `sock.fetchRecentConversations`:

```ts theme={null}
// 10 chats with 10 messages each, which is also the default
await sock.fetchRecentConversations(10, 10)
```

The answer arrives in `messaging-history.set` with `syncType` set to `proto.HistorySync.HistorySyncType.RECENT_CONVERSATIONS_ON_DEMAND`.

Both need the phone to be online, and older WhatsApp versions may not answer `fetchRecentConversations`.

## When a part is missing

The history arrives in parts. If the connection breaks while Baileys downloads one of the first parts (`INITIAL_BOOTSTRAP`), it tries twice more. It doesn't try again after a timeout, or for other parts. When a part still can't be downloaded or read, `messaging-history.error` tells you which one, and nothing from it is imported.

```typescript theme={null}
sock.ev.on('messaging-history.error', ({ syncType, chunkOrder, attempts }) => {
  console.log('missing history chunk', syncType, chunkOrder, 'after', attempts, 'attempts')
})
```

For history you asked for, `peerDataRequestSessionId` is the ID of the request when the phone includes it. `retriable` is `true` when it looks like a temporary network problem. Baileys doesn't ask the phone for the part again. To get older messages of one chat, use `fetchMessageHistory`.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.