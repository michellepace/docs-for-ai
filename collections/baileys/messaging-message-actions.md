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

# Message actions

> Edit, delete, mark as read, and update typing or online presence.

Beyond sending new messages, Baileys gives you methods to manage the lifecycle of messages: deleting them for all participants, editing previously sent content, marking messages as read, and broadcasting your presence state (typing, recording, online) to a chat.

## Delete a message for everyone

Pass the `key` of the message you want to remove inside a `delete` content object. This removes the message for all participants in the chat.

> [tab] Android
>
> ![The notice that a message was deleted](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/deleted/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=defbb0821614346483b2b21b208bb058)

> [tab] Web
>
> ![The notice that a message was deleted](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/deleted/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=fb3765bd67fa12c2f04aa99d3e88f853)

Deleted message

```typescript theme={null}
const msg = await sock.sendMessage(jid, { text: 'hello world' })
await sock.sendMessage(jid, { delete: msg!.key })
```

> [!NOTE]
>
> To delete a message only for yourself (not for other participants), use `sock.chatModify` with `deleteForMe` instead. See the [chat management](https://baileys.wiki/messaging/chat-management.md) page for details.

## Edit a message

Pass the updated content along with the `edit` field set to the key of the original message. You can include any editable content type in the same call.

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

Baileys sends the edit as a `protocolMessage` of type `MESSAGE_EDIT`. To receive edits from others, see [Edits](https://baileys.wiki/messaging/message-addons.md#edits).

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

The edit holds only the caption, as in WhatsApp Web. If you keep messages, merge it into the stored media message with [`applyMessageEdit`](https://baileys.wiki/messaging/message-addons#apply-an-edit).

## Mark messages as read

Baileys requires you to mark individual message keys as read explicitly — you cannot mark an entire chat read in one call. This means you need to track the keys of unread messages yourself (for example, by storing them in your data store as they arrive).

```typescript theme={null}
const key = message.key
// can pass multiple keys to read multiple messages as well
await sock.readMessages([key])
```

You can access the message ID from any `WAMessage` using `message.key.id`.

For other receipt types and for tracking the status of your own messages, see [Receipts and read status](https://baileys.wiki/messaging/receipts.md).

## Update presence

Call `sendPresenceUpdate` to show "typing…" or "recording audio…" in a chat. `composing`, `recording` and `paused` need the chat's JID. `available` and `unavailable` are for your whole account, so they take no JID.

```typescript theme={null}
await sock.sendPresenceUpdate('composing', jid)
```

The `presence` argument accepts the following values from the `WAPresence` type:

| Value | Meaning |
| - | - |
| `available` | You are online |
| `unavailable` | You are offline |
| `composing` | You are typing a message |
| `recording` | You are recording a voice note |
| `paused` | You stopped typing (typing paused) |

> [!WARNING]
>
> Presence updates expire after approximately 10 seconds. If you want to keep showing "typing…" you need to send repeated updates.

> [!NOTE]
>
> If a desktop client is active, WhatsApp does not send push notifications to your phone. Mark your Baileys client as offline using `sock.sendPresenceUpdate('unavailable')` if you want push notifications to reach your phone while the bot is running.

For handling incoming calls, see [Handle WhatsApp calls](https://baileys.wiki/advanced/calls.md).


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.