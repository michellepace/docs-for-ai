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

# Manage chats

> Archive, mute, pin, clear and delete chats, star messages, and set your favorites.

`sock.chatModify(change, jid)` changes how a chat looks in your account: archived, muted, pinned, read or deleted. The change syncs to your phone and your other devices. The other people in the chat don't notice.

> [!WARNING]
>
> If you send a malformed change, WhatsApp may log you out of all your devices. Pass the right `lastMessages` where it is needed.

## The last message of the chat

Archiving, marking as read, clearing and deleting need `lastMessages`. It tells your other devices up to which message the change applies. Pass the newest message of the chat from your [store](https://baileys.wiki/concepts/data-store.md):

```typescript theme={null}
import type { WAMessage } from 'baileys'

const lastMessagesOf = (msg: WAMessage) => [{ key: msg.key, messageTimestamp: msg.messageTimestamp }]

await sock.chatModify({ archive: true, lastMessages: lastMessagesOf(newestMessage) }, jid)
```

Baileys throws a 400 error when the message has no `key.id`, `key.remoteJid` or `messageTimestamp`, or when a message from someone else in a group has no `key.participant`.

## Archive a chat

Set `archive: false` to unarchive it.

> [tab] Android
>
> ![The list of archived chats with one chat in it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-archived-chats/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=d25a1a6aa883e6c3af345f04ab119b26)

> [tab] Web
>
> ![The list of archived chats with one chat in it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-archived-chats/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=7662f10995079265498d507e07a6ddf0)

Archived chats

```typescript theme={null}
const lastMsgInChat = await getLastMessageInChat(jid) // implement this on your end
await sock.chatModify({ archive: true, lastMessages: [lastMsgInChat] }, jid)
```

Archiving a pinned chat also unpins it, as in WhatsApp.

## Mute a chat

`mute` is the time the mute ends, in Unix milliseconds. Use `-1` to mute a chat with no end, and `null` to unmute it.

```typescript theme={null}
// mute for 8 hours
await sock.chatModify({ mute: Date.now() + 8 * 60 * 60 * 1000 }, jid)
// mute until you unmute it
await sock.chatModify({ mute: -1 }, jid)
// unmute
await sock.chatModify({ mute: null }, jid)
```

## Pin a chat

> [tab] Android
>
> ![The chat list with a pinned chat at the top, unread chats and a muted chat](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-chat-list/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=9d26261a82eaa87b22ebb07816acdc77)

> [tab] Web
>
> ![The chat list with a pinned chat at the top, unread chats and a muted chat](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-chat-list/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=197747f30cfe578dc19c8e34d4464a8b)

Chat list

```typescript theme={null}
await sock.chatModify({
        pin: true // or `false` to unpin
    },
    jid
)
```

Pinning an archived chat also unarchives it. When you pin, `lastMessages` is optional. It tells your other devices up to which message the unarchive applies:

```typescript theme={null}
await sock.chatModify({ pin: true, lastMessages: [lastMsgInChat] }, jid)
```

If another device archives or pins the same chat at that moment, the call can fail with status 409 and change nothing. Check the chat before you try again.

## Mark a chat read or unread

This sets the unread mark of the chat on your devices. To send blue ticks, [mark messages as read](https://baileys.wiki/messaging/receipts.md#mark-messages-as-read).

```typescript theme={null}
const lastMsgInChat = await getLastMessageInChat(jid) // implement this on your end
// mark it unread
await sock.chatModify({ markRead: false, lastMessages: [lastMsgInChat] }, jid)
```

## Favorite chats

`setFavorites` replaces the list of favorite chats, in order. It takes up to 100 people and groups. Build the new list from the last `favorites.update` event, because whatever you leave out is removed.

```typescript theme={null}
import { existsSync, readFileSync, writeFileSync } from 'node:fs'

// before makeWASocket(), so you don't miss a change while the file loads
const file = 'favorites.json'
let favorites: string[] | undefined = existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) : undefined

const sock = makeWASocket({ auth: state })

sock.ev.on('favorites.update', ({ ids }) => {
  favorites = ids
  try {
    writeFileSync(file, JSON.stringify(ids))
  } catch (err) {
    console.error('favorites not saved', err)
  }
})

// once connected
if (favorites) await sock.setFavorites([...favorites, jid])
await sock.setFavorites([]) // remove all of them
```

If another device changes the list at the same moment, the call throws a `Boom` with status 409. Your listener has the new list by then, so build yours again and retry.

Baileys doesn't send `favorites.update` again after a restart, so save it. With a database, write the changes in the order they arrive. If you never received one, or your app may have crashed before it saved the last one, change the favorites on the phone once: every change sends the full list. Favorites need a phone whose WhatsApp version supports them.

## Clear a chat

Clearing a chat removes its messages while keeping the chat in your list. Pass `keepStarred: true` to leave starred messages intact (default `false`).

```typescript theme={null}
const lastMsgInChat = await getLastMessageInChat(jid) // implement this on your end
await sock.chatModify(
    {
        clear: true,
        keepStarred: true,
        lastMessages: [
            {
                key: lastMsgInChat.key,
                messageTimestamp: lastMsgInChat.messageTimestamp
            }
        ]
    },
    jid
)
```

When you clear a chat on another device, Baileys emits [`chats.clear`](https://baileys.wiki/concepts/event-reference#chats). See [Apply a cleared chat](https://baileys.wiki/concepts/data-store.md#apply-a-cleared-chat) to update your store.

## Delete a chat

This removes the chat from your list:

```typescript theme={null}
const lastMsgInChat = await getLastMessageInChat(jid) // implement this on your end
await sock.chatModify({
        delete: true,
        lastMessages: [
            {
                key: lastMsgInChat.key,
                messageTimestamp: lastMsgInChat.messageTimestamp
            }
        ]
    },
    jid
)
```

## Delete a message for me

This removes the message from your own devices. Other people in the chat still see it. Pass the message's full key: for someone else's message in a group it must have `participant`. `deleteMedia` also removes the downloaded file from your devices.

```typescript theme={null}
await sock.chatModify(
    {
        deleteForMe: {
            deleteMedia: true,
            key: message.key,
            timestamp: Number(message.messageTimestamp)
        }
    },
    jid
)
```

## Star a message

Set `star: true` to star messages and `star: false` to unstar them. You can batch multiple messages in the same call. For someone else's message in a group, also pass its `participant` from the message key.

> [tab] Android
>
> ![The list of starred messages](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-starred-messages/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=766031b057afd5416efdd4caf838871e)

> [tab] Web
>
> ![The list of starred messages](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-starred-messages/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=205464f4486134d88763c62f62a22213)

Starred messages

```typescript theme={null}
await sock.chatModify({
        star: {
            messages: [
                {
                    id: 'messageID',
                    fromMe: true // or `false`
                }
            ],
            star: true // - true: Star Message; false: Unstar Message
        }
    },
    jid
)
```

`sock.star` does the same in one line:

```typescript theme={null}
await sock.star(jid, [{ id: message.key.id!, fromMe: !!message.key.fromMe, participant: message.key.participant }], true)
```

## Related

* [App state](https://baileys.wiki/concepts/app-state.md): how these changes sync between devices
* [Disappearing messages](https://baileys.wiki/messaging/disappearing-messages.md)
* [Labels](https://baileys.wiki/features/labels.md) for business accounts


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.