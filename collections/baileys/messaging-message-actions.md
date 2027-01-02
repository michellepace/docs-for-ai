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

# Edit, delete, react and pin

> Edit, delete, react to, pin, keep and comment on messages, and handle it when others do.

Every action here needs the `key` of the message it is about. You get it from a message you received, or from what `sendMessage` returned:

```typescript theme={null}
const sent = await sock.sendMessage(jid, { text: 'hello world' })
await sock.sendMessage(jid, { delete: sent!.key })
```

## Edit a message

Send the new content with `edit` set to the key of your message:

> [tab] Android
>
> ![A message with the Edited label](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/edited/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=a5970fa5009070aaa74d486db0cdb76c)

> [tab] Web
>
> ![A message with the Edited label](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/edited/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=e7d01aedb3e3288b73800a3f31c26e2b)

Edited message

```typescript theme={null}
const sent = await sock.sendMessage(jid, { text: 'hello world' })

await sock.sendMessage(jid, {
      text: 'updated text goes here',
      edit: sent!.key,
    });
```

### Edit only a caption

`editCaption` changes the caption of a photo, video or document you sent. The file is not uploaded again. Set `mediaType` to `'image'`, `'video'` or `'document'`.

> [tab] Android
>
> ![A video with a new caption and the Edited label](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/edited-video-caption/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=031e52a109eb59185c7b9127ee3f61fd)

> [tab] Web
>
> ![A video with a new caption and the Edited label](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/edited-video-caption/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=3acbafdd8d3a65c980f5ca2396ae59ae)

Edited caption

```typescript theme={null}
const photo = await sock.sendMessage(jid, { image: { url: './photo.jpg' }, caption: 'Our new shop' })

await sock.sendMessage(jid, {
  editCaption: { key: photo!.key, mediaType: 'image', caption: 'Our new shop, open from Monday' }
})
```

You can add `mentions` and `groupMentions` next to `editCaption`. The message must be your own and in the chat you send the edit to, or `sendMessage` throws a `Boom` error with status 400. If one side is a LID and the other a phone number that Baileys can't match yet, it can't check the chat and sends the edit. The caption can't be empty, because WhatsApp ignores an edit without one. In a channel, use `edit` with the media instead.

The edit holds only the caption, as in WhatsApp Web. If you keep messages, merge it into the stored media message with [`applyMessageEdit`](#apply-an-edit).

### When someone edits

An edit arrives as `messages.update`. The key names the parent and whoever sent the edit, and the new content is in `update.message.editedMessage.message`. `update.messageTimestamp` is the time of the edit.

```typescript theme={null}
sock.ev.on('messages.update', updates => {
  for (const { key, update } of updates) {
    const edited = update.message?.editedMessage?.message
    if (edited) {
      const text = edited.conversation ?? edited.extendedTextMessage?.text
      console.log(`message ${key.id} edited to:`, text)
    }
  }
})
```

`update.editTimestampMs` holds the time in milliseconds, if the sender included it. Otherwise only `update.messageTimestamp` tells the time, in seconds.

Baileys checks the author of an encrypted edit for you. An edit that is not encrypted has no such check, so compare the chat and the author before you change a stored message, or use `applyMessageEdit`.

### Apply an edit

`applyMessageEdit` puts an edit into the message you stored, by the rules of WhatsApp Web. It returns a new message and does not change the stored one.

```typescript theme={null}
import { applyMessageEdit, type WAMessage, type WAMessageKey } from 'baileys'

// your stored messages, by chat, id and direction
const messages = new Map<string, WAMessage>()
const messageKey = (key: WAMessageKey) => `${key.remoteJid}:${key.id}:${key.fromMe ? 'me' : 'them'}`

sock.ev.on('messages.update', updates => {
  for (const change of updates) {
    if (!change.update.message?.editedMessage) continue
    // the message can be stored under the LID or the phone number of the chat
    for (const remoteJid of [change.key.remoteJid, change.key.remoteJidAlt]) {
      const id = messageKey({ ...change.key, remoteJid })
      const stored = messages.get(id)
      if (stored) messages.set(id, applyMessageEdit(stored, change))
    }
  }
})
```

* The edit must have the ID, the chat and the author of the stored message. If they can't be matched, it is ignored. In a group, that includes an author known only by LID on one side and only by phone number on the other.
* An edit that is older than the last one is ignored. Store the returned message, because its `editTimestampMs` holds the time of the last edit. If the sender included no milliseconds, edits from the same second are applied in the order you pass them.
* An edited caption arrives without the photo, video or file, as WhatsApp Web sends it. It is merged into the stored message, which keeps the file. An edited text keeps its quote. The edit decides whether the message is a spoiler.
* A cancelled event stays cancelled.
* An edit can't turn a message into another kind, such as a text into a photo. Edits of forwarded messages are ignored.

The result keeps `messageContextInfo`, so later votes, edits and reactions can still be decrypted with it.

## Delete a message for everyone

Pass the key in `delete`. The message disappears for everyone in the chat:

> [tab] Android
>
> ![The notice that a message was deleted](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/deleted/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=defbb0821614346483b2b21b208bb058)

> [tab] Web
>
> ![The notice that a message was deleted](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/deleted/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=fb3765bd67fa12c2f04aa99d3e88f853)

Deleted message

```typescript theme={null}
await sock.sendMessage(jid, { delete: msg.key })
```

When someone else deletes a message, `messages.update` arrives for it with `update.messageStubType` set to `REVOKE` and `update.message` set to `null`.

To remove a message only from your own devices, use [`deleteForMe`](https://baileys.wiki/messaging/chat-management#delete-a-message-for-me).

## React to a message

Send the emoji and the key of the message. An empty `text` removes your reaction:

> [tab] Android
>
> ![A message with a blue heart below it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/reaction/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=cf9f63f6d8e294276ced722273f608fc)

> [tab] Web
>
> ![A message with a blue heart below it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/reaction/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=b7d2ca41e8b8345ef458eebd0d7d39f5)

Reaction

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        react: {
            text: '💖', // use an empty string to remove the reaction
            key: message.key
        }
    }
)
```

To react to a channel post, the key needs the post's `server_id`. See [Post to a channel](https://baileys.wiki/features/newsletters.md#post-to-a-channel).

### React with a sticker

`stickerReaction` reacts with a sticker instead of an emoji. The sticker is a WebP file, as in a [sticker message](https://baileys.wiki/messaging/media-messages.md#sticker). Set `isAnimated: true` if it moves. To remove the reaction, delete the message you sent:

> [tab] Android
>
> ![A message with a small sticker in its corner](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/sticker-reaction-static/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=4ce036fb738311c48c583524b627d1d4)

Sticker reaction

```typescript theme={null}
const sent = await sock.sendMessage(jid, {
    stickerReaction: {
        key: message.key,
        sticker: { url: './heart.webp' }
    }
})

// remove it again
if (sent) await sock.sendMessage(jid, { delete: sent.key })
```

This works in individual chats and groups. In a group, the key needs the `participant` who wrote the message, as in every key from `messages.upsert`. Phones show the sticker in the corner of the message. WhatsApp Web shows a note in its place.

WhatsApp is still turning sticker reactions on. Without them, Android says that this version doesn't support the message, and WhatsApp Web shows a normal sticker in the chat. Use an emoji if everyone should see your reaction.

### Read reactions

Reactions arrive in `messages.reaction`. `key` is the message that was reacted to, and `reaction.key` tells you who reacted. An empty `reaction.text` means that the reaction was removed.

```typescript theme={null}
import { getKeyAuthor } from 'baileys'

sock.ev.on('messages.reaction', reactions => {
  for (const { key, reaction } of reactions) {
    const who = getKeyAuthor(reaction.key, sock.user?.id)
    if (reaction.text) {
      console.log(`${who} reacted ${reaction.text} to ${key.id}`)
    } else {
      console.log(`${who} removed their reaction from ${key.id}`)
    }
  }
})
```

To keep reactions on a stored message, call `updateMessageWithReaction(storedMessage, reaction)`. It keeps one reaction per author.

### Read sticker reactions

A reaction with a sticker is a sticker message linked to the message it reacts to. It arrives in `messages.upsert`, not in `messages.reaction`. `getStickerReaction` tells it apart from a normal sticker and gives you the key of the message it reacts to:

```typescript theme={null}
import { downloadMediaMessage, getStickerReaction } from 'baileys'

sock.ev.on('messages.upsert', async ({ messages }) => {
  for (const msg of messages) {
    const reaction = getStickerReaction(msg.message)
    if (!reaction) continue

    try {
      const webp = await downloadMediaMessage(msg, 'buffer', {}, { logger, reuploadRequest: sock.updateMediaMessage })
      console.log(`${webp.length} bytes, sent to ${reaction.key.id}`)
    } catch (error) {
      console.error('could not download the sticker', error)
    }
  }
})
```

When someone removes the reaction, the sticker is deleted like any other message.

## Pin a message

Pass the key as `pin`, and say in `type` whether to pin or unpin it. `time` is how long the pin lasts, 24 hours by default:

> [tab] Android
>
> ![A message with a pin next to the time, and a notice that it was pinned](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/pin/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=1d14e8660c19a736c12ea38ad15d28d9)

> [tab] Web
>
> ![A message with a pin next to the time, and a notice that it was pinned](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/pin/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=5c0fee963be0b2ee0b9f42a52e4df2ba)

Pinned message

```typescript theme={null}
import { proto } from 'baileys'

await sock.sendMessage(jid, {
    pin: message.key,
    type: proto.PinInChat.Type.PIN_FOR_ALL,
    time: 86400
})

await sock.sendMessage(jid, {
    pin: message.key,
    type: proto.PinInChat.Type.UNPIN_FOR_ALL
})
```

| Duration | Seconds |
| - | - |
| 24 hours | 86400 |
| 7 days | 604800 |
| 30 days | 2592000 |

## Keep a message

In a chat with [disappearing messages](https://baileys.wiki/messaging/disappearing-messages.md), `keep` saves a message for everyone and `unkeep` lets it disappear again:

> [tab] Web
>
> ![A message with a bookmark next to the time, in a chat with disappearing messages](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/keep/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=f1cc17ee9691421c154a54c08081104e)

Kept message

```typescript theme={null}
await sock.sendMessage(jid, { keep: message.key })

await sock.sendMessage(jid, { unkeep: message.key })
```

## Track pins and kept messages

Pins and keeps from other people arrive as messages of their own. `getPinUpdate` and `getKeepUpdate` tell you which message each one is about and what changed. Pass the last change you stored for that message, and they return `undefined` for one that is older.

```typescript theme={null}
import { getKeepUpdate, getPinUpdate, normalizeMessageContent, type KeepUpdate, type PinUpdate } from 'baileys'

const keeps = new Map<string, KeepUpdate>()
const pins = new Map<string, PinUpdate>()

sock.ev.on('messages.upsert', ({ messages }) => {
    const me = sock.user
    if (!me) return

    for (const msg of messages) {
        const content = normalizeMessageContent(msg.message)
        const target = content?.keepInChatMessage?.key?.id ?? content?.pinInChatMessage?.key?.id
        if (!target) continue

        const id = `${msg.key.remoteJid}:${target}`
        const keep = getKeepUpdate(msg, me, keeps.get(id))
        if (keep) keeps.set(id, keep) // keep.action is 'keep' or 'undo'

        const pin = getPinUpdate(msg, me, pins.get(id))
        if (pin) pins.set(id, pin) // pin.expiresAt is in Unix seconds
    }
})
```

* The person who sends a change also says who wrote the message. Before you save a result, find the message in your store and check that it has the same author as `keep.key` or `pin.key`: the same `fromMe` and, for other people's messages in a group, the same `participant`. Otherwise a group member could block a keep in someone else's name.
* A pin ends at `expiresAt`. WhatsApp sends no message when that happens, so check the time yourself.
* When the author of a message undoes a keep, `authorVeto` is `true`. After that, only the author can keep the message again.
* `WEB_PIN_DURATION` is the 7 days WhatsApp Web uses by default. Pass it as `time` when you pin.

## Comment on an announcement

In the announcement group of a community, people can comment on a post. Pass the key of the post and your text:

```typescript theme={null}
await sock.sendMessage(announcementGroupJid, {
  comment: { key: post.key, text: 'Thanks for the update!' }
})
```

Baileys encrypts the comment with the secret of the post. If it has not seen the post, or did not save its secret because of [`persistAllMessageSecrets: false`](https://baileys.wiki/concepts/message-delivery#save-fewer-secrets), `getMessage` can return the post, or you can pass the secret as `messageSecret`. Without the secret, `sendMessage` throws a `Boom` error with status 400. A comment names the author of the post by LID, so you get the same error if that LID is not known, or if the group is not the announcement group of a community. Comments can't be scheduled.

Comments from others arrive as new messages in `messages.upsert`. `commentMetadata.commentParentKey` is the key of the post:

```typescript theme={null}
sock.ev.on('messages.upsert', ({ messages }) => {
  for (const msg of messages) {
    const parent = msg.commentMetadata?.commentParentKey
    if (parent) {
      console.log(`comment on ${parent.id}:`, msg.message?.conversation)
    }
  }
})
```

## Related

* [Star a message](https://baileys.wiki/messaging/chat-management.md#star-a-message): a mark only you can see
* [Receipts](https://baileys.wiki/messaging/receipts.md): mark messages as read
* [Polls and events](https://baileys.wiki/messaging/polls-and-events.md): vote, answer and change them


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.