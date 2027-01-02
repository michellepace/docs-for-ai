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

# Send messages

> Send text, replies, mentions, locations and contacts, schedule a message, and control link previews.

You send everything with one method. `jid` is the chat, `content` says what to send, and `options` holds settings for this one message:

```typescript theme={null}
await sock.sendMessage(jid, content, options)
```

This page covers text and other simple messages. Each of the bigger topics has its own page:

| You want to send | See |
| - | - |
| Photos, videos, audio, documents, stickers | [Send media](https://baileys.wiki/messaging/media-messages.md) |
| Polls and events | [Polls and events](https://baileys.wiki/messaging/polls-and-events.md) |
| Buttons, lists, carousels | [Buttons and lists](https://baileys.wiki/messaging/interactive-messages.md) |
| Questions with answers | [Forms](https://baileys.wiki/messaging/forms.md) |
| A Pix key, a boleto, an order | [Payment buttons](https://baileys.wiki/messaging/payment-buttons.md) |
| An edit, a deletion, a reaction, a pin | [Edit, delete, react and pin](https://baileys.wiki/messaging/message-actions.md) |
| A Status or a channel post | [Status](https://baileys.wiki/features/broadcasts-stories.md), [Channels](https://baileys.wiki/features/newsletters.md) |
| A protobuf message of your own | [Send raw messages](https://baileys.wiki/advanced/raw-messages.md) |

If you don't know the `jid` of a phone number yet, look it up with [`onWhatsApp`](https://baileys.wiki/features/contacts#check-if-a-number-is-on-whatsapp). [JIDs and LIDs](https://baileys.wiki/concepts/jids.md) explains the format.

## Text

Put the message in `text`. WhatsApp's own formatting works, such as `*bold*` and `_italic_`.

> [tab] Android
>
> ![A text message with bold and italic words](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/text/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=153e6b1369f7cba9384ccdf7130d725f)

> [tab] Web
>
> ![A text message with bold and italic words](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/text/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=e9742a6ccb4c3ef8c9234f1045020290)

Text

> [tab] Android
>
> ![A message with bold, italic, crossed-out and code text and a bulleted list](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/text-formatted/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=6505fc5a3260911975cbbb97e3085f5c)

> [tab] Web
>
> ![A message with bold, italic, crossed-out and code text and a bulleted list](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/text-formatted/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=dc3e7d704ef874de62e822760d0a3e7b)

Formatted text

```typescript theme={null}
await sock.sendMessage(jid, { text: 'hello world' })
```

## Reply to a message

Pass the message you answer as `quoted`. This works with every kind of message:

> [tab] Android
>
> ![A message that quotes the one it answers](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/reply/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=ec7e0b8a07ba3ce1f19a9e68aac8b680)

> [tab] Web
>
> ![A message that quotes the one it answers](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/reply/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=d1a4c5fc6297a47a1fccf6514063e757)

Reply

```typescript theme={null}
await sock.sendMessage(jid, { text: 'hello world' }, { quoted: message })
```

`quoted` needs both the `key` and the content in `message`. Without content, Baileys sends your message without the quote and logs a warning. This often happens with helper objects such as `m.quoted` from bot frameworks, which keep the content under another name.

The quote carries what WhatsApp Web puts in one. For example, a quoted poll holds only its question, and a quoted message does not carry its own quote.

A channel post can only quote a post from the same channel, so Baileys leaves out a quote from another chat.

To quote the message that someone replied to, build it from the reply's `contextInfo`:

```typescript theme={null}
import { getContentType, normalizeMessageContent } from 'baileys'

const content = normalizeMessageContent(m.message)
const type = getContentType(content)
const context = type ? (content as any)[type]?.contextInfo : undefined

if (context?.quotedMessage) {
    const repliedTo = {
        key: { remoteJid: context.remoteJid || m.key.remoteJid, id: context.stanzaId, participant: context.participant },
        message: context.quotedMessage
    }
    await sock.sendMessage(m.key.remoteJid!, { text: 'hello world' }, { quoted: repliedTo })
}
```

## Mention people

Write `@` and the number in the text, and list the full JIDs in `mentions`:

> [tab] Web
>
> ![A group message in which the name of a person is highlighted](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/mention/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=7c0820fe5e96ed533b44babc7e8cf279)

Mention

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        text: '@12345678901',
        mentions: ['12345678901@s.whatsapp.net']
    }
)
```

The people in `mentions` are the ones who get mentioned. Without the `@number` in the text, WhatsApp doesn't highlight the mention.

Baileys sends `mentions` exactly as you pass them and doesn't convert between phone numbers and LIDs. You can use the participant IDs from `groupMetadata`, whichever form they have.

### Mention everyone in a group

`mentionAll: true` mentions every member without a list of JIDs. Add `@all` to the text so that people can see the mention:

> [tab] Android
>
> ![A group message in which @all is highlighted](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/mention-all/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=b7e43af73ec666534b71b93fe1fec188)

> [tab] Web
>
> ![A group message in which @all is highlighted](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/mention-all/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=4f6f5812da71d2fc5b6335563e8d8621)

Mention of everyone

```typescript theme={null}
await sock.sendMessage(
    groupJid,
    {
        text: '@all meeting starts in 5 minutes',
        mentionAll: true
    }
)
```

On the message you receive, this is `contextInfo.nonJidMentions`. No JIDs are added to `mentionedJid`.

### Mention a group

List the group in `groupMentions` and write `@` and its JID in the text. People see the name you give in `groupSubject`, and can open the group. Use it for other groups of the same community.

```typescript theme={null}
await sock.sendMessage(jid, {
    text: 'Questions go to @120363000000000001@g.us',
    groupMentions: [{ groupJid: '120363000000000001@g.us', groupSubject: 'Support' }]
})
```

`groupMentions` also works with captions and edits.

## Forward a message

Pass a stored `WAMessage` as `forward`. Messages from other people get the "Forwarded" label.

> [tab] Android
>
> ![A message, and below it the same message marked as forwarded](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/forwarded/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=f48a99d78f8ff1c897e68077f75d7f9a)

> [tab] Web
>
> ![A message, and below it the same message marked as forwarded](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/forwarded/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=2f1301e8a209de9a52f237a9b9e9407b)

Forwarded message

```typescript theme={null}
const msg = getMessageFromStore() // implement this on your end
await sock.sendMessage(jid, { forward: msg }) // WA forward the message!
```

Forwarding your own message does not add the label, but a message that already has it keeps it. Set `force: true` to add the label:

```typescript theme={null}
await sock.sendMessage(jid, { forward: msg, force: true })
```

The WhatsApp apps don't let people forward every message, for example view once media, live locations and polls. Baileys sends whatever you pass. `getForwardInfo` tells what the apps would do:

```typescript theme={null}
import { getForwardInfo } from 'baileys'

const info = getForwardInfo(msg)
if (info.canForward) {
    await sock.sendMessage(jid, { forward: msg })
} else {
    console.log('WhatsApp does not forward this message:', info.reason)
}
```

`isFrequentlyForwarded` is `true` for a message that was forwarded many times. `nextScore` is the forwarding score your copy gets.

## Location

Pass the latitude and the longitude to send a pin on the map:

> [tab] Android
>
> ![A map with a pin, the name of the place and its address](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/location-place/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=922489968040c1f610cf9a99abe37ff0)

> [tab] Web
>
> ![A map with a pin, the name of the place and its address](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/location-place/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=6823dd360a69cf7add880271ccb5a307)

Location

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        location: {
            degreesLatitude: 24.121231,
            degreesLongitude: 55.1121221
        }
    }
)
```

To ask someone for their location, send `requestLocation`. Not every WhatsApp app shows it: WhatsApp Web can't, and some phones say that the message isn't supported. Ask in a normal text message too.

```typescript theme={null}
await sock.sendMessage(jid, { requestLocation: true })
```

## Contact cards

Write the contact as a vCard and pass it with a `displayName`. `waid` is the number on WhatsApp, which lets people open the chat:

> [tab] Android
>
> ![A contact card with a Message button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/contact/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=ce6630ae30e95256bfcc5c5d996fa386)

> [tab] Web
>
> ![A contact card with a Message button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/contact/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=8f17fccd8096d88a4d9fc6968e513acc)

Contact

> [tab] Android
>
> ![A card for two contacts with a View all button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/contacts/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=af3d8e023d737a9af01c5320707fc188)

> [tab] Web
>
> ![A card for two contacts with a View all button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/contacts/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=2d31d6ea549593ca14a1e09b3f2bcde7)

Several contacts

```typescript theme={null}
const vcard = 'BEGIN:VCARD\n' // metadata of the contact card
            + 'VERSION:3.0\n'
            + 'FN:Jeff Singh\n' // full name
            + 'ORG:Ashoka Uni;\n' // the organization of the contact
            + 'TEL;type=CELL;type=VOICE;waid=911234567890:+91 12345 67890\n' // WhatsApp ID + phone number
            + 'END:VCARD'

await sock.sendMessage(
    jid,
    {
        contacts: {
            contacts: [{ displayName: 'Jeff', vcard }]
        }
    }
)
```

To send several contacts in one message, add them to the array. The outer `displayName` is the title of the message:

```typescript theme={null}
await sock.sendMessage(jid, {
    contacts: {
        displayName: '2 contacts',
        contacts: [
            { displayName: 'Jeff', vcard: jeffVcard },
            { displayName: 'Ana', vcard: anaVcard }
        ]
    }
})
```

## Ask for a phone number

In a chat where you only know the other person's [LID](https://baileys.wiki/concepts/jids.md), you can ask for their phone number or share yours. WhatsApp offers the request to business accounts.

> [tab] Web
>
> ![A request to share your phone number, with a button to do it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/request-phone-number/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=ad1ae51ca987e49c4678f69654524182)

Request

> [tab] Web
>
> ![The notice that someone shared their phone number](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/share-phone-number/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=c8dcd9c6e5e87c3395d0165bb811a2b8)

Shared number

```typescript theme={null}
// ask for their number
await sock.sendMessage(lidJid, { requestPhoneNumber: true })

// share yours
await sock.sendMessage(lidJid, { sharePhoneNumber: true })
```

## Schedule a message

Pass `scheduledTimestamp` to have WhatsApp post the message later. It takes a `Date` or a time in unix seconds, and it must be in the future.

```typescript theme={null}
const sent = await sock.sendMessage(
    jid,
    { text: 'Happy birthday!' },
    { scheduledTimestamp: new Date('2027-01-01T09:00:00Z') }
)

// changed your mind
await sock.unscheduleMessage(jid, sent!.key)
```

You can schedule text, or one image or video that isn't view once, in individual chats and groups. Anything else is rejected before it is sent, with a 400 error. If the chat already has as many scheduled messages as WhatsApp allows, the server refuses the message and `sendMessage` throws an error with status code 419.

Until then, recipients have only an encrypted copy. Your own copy is kept in [`scheduledMessageCache`](https://baileys.wiki/concepts/socket-config#scheduledmessagecache), and when WhatsApp posts it, Baileys emits it in `messages.upsert`. `unscheduleMessage` only works for messages sent from this socket while that cache still has them. See [scheduled messages](https://baileys.wiki/messaging/receiving-messages.md#scheduled-messages-from-others) for the receiving side.

## Link previews

To show a preview for links in your messages, install `link-preview-js`:

```bash theme={null}
yarn add link-preview-js
```

Baileys then finds the first link in `text`, reads the page and adds the preview:

> [tab] Android
>
> ![A link with a small picture, a title and a description](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/link-preview/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=b3949d59cbcc0415ab07c4738997e92f)

> [tab] Web
>
> ![A link with a small picture, a title and a description](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/link-preview/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=4ddb24e0948283785b1bab1794c87b5f)

Link preview

> [tab] Android
>
> ![A link with a large picture, a title and a description](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/link-preview-large/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=f290804aa6b632cd02f61d80cf06dd5b)

> [tab] Web
>
> ![A link with a large picture, a title and a description](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/link-preview-large/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=b36a410251aee8415daeb45e1e0967b3)

Large link preview

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        text: 'Hi, this was sent using https://github.com/whiskeysockets/baileys'
    }
)
```

Set `linkPreview` to `null` to send one message without a preview:

> [tab] Android
>
> ![A message with only the link](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/link/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=78e97ba7ea9846ea1653080686127db9)

> [tab] Web
>
> ![A message with only the link](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/link/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=b1845fbc7146fadb50809a9772675755)

No preview

```typescript theme={null}
await sock.sendMessage(jid, {
    text: 'https://example.com',
    linkPreview: null
})
```

Or write the preview yourself. This needs no extra package. `matched-text` must be the link as it appears in `text`:

```typescript theme={null}
await sock.sendMessage(jid, {
    text: 'Read this: https://example.com/post',
    linkPreview: {
        'canonical-url': 'https://example.com/post',
        'matched-text': 'https://example.com/post',
        title: 'My post',
        description: 'What we learned this year',
        jpegThumbnail: thumbnailBuffer
    }
})
```

`getUrlInfo(url)` returns the same object for a link, so you can fetch it once and reuse it. It only opens public addresses and rejects local and private ones. For a large image in the preview, pass `generateHighQualityLinkPreview: true` to `makeWASocket`.

## Send options

The third argument holds the options for this message only:

| Option | What it does |
| - | - |
| `quoted` | The message to reply to. |
| `ephemeralExpiration` | Makes the message disappear after this many seconds. See [Disappearing messages](https://baileys.wiki/messaging/disappearing-messages.md). |
| `ephemeralSettingTimestamp`, `disappearingMode` | When the chat's timer was set, and by whom. See [Copy the chat's timer](https://baileys.wiki/messaging/disappearing-messages.md#copy-the-chats-timer). |
| `scheduledTimestamp` | Has WhatsApp post the message later. See [Schedule a message](#schedule-a-message). |
| `messageId` | Uses your own message ID, so you can save it before you send. Create it with `generateMessageIDV2`. |
| `timestamp` | The `Date` to put on the returned message. The default is now. |
| `useCachedGroupMetadata` | Set it to `false` to fetch the group's members from WhatsApp instead of using your [`cachedGroupMetadata`](https://baileys.wiki/concepts/message-delivery#cachedgroupmetadata). |
| `mediaUploadTimeoutMs` | See [Upload timeout](https://baileys.wiki/messaging/media-messages.md#upload-timeout). |
| `groupStatus`, `statusJidList`, `statusMentions`, `statusAudience`, `backgroundColor`, `font` | Options for Status. See [Status](https://baileys.wiki/features/broadcasts-stories.md). |

```typescript theme={null}
import { generateMessageIDV2 } from 'baileys'

const sent = await sock.sendMessage(
    jid,
    { text: 'Your order has shipped' },
    { messageId: generateMessageIDV2(sock.user?.id) }
)

console.log(sent?.key.id)
```

To set `contextInfo` fields yourself, put `contextInfo` in the content, next to `text` or the media. Baileys merges it with the fields it writes for `mentions` and `quoted`.

## Good to know

* `sendMessage` returns the `WAMessage` it sent. Save it like any other message. You need its `key` to edit, delete, pin or quote it, and [`getMessage`](https://baileys.wiki/concepts/message-delivery#getmessage) needs its content when a device asks for it again. The only call that returns `undefined` is changing the disappearing messages timer of a group.
* It resolves when the message is on its way, not when it arrived. To know more, see [Receipts](https://baileys.wiki/messaging/receipts.md).
* The full types are [`AnyMessageContent`](https://baileys.wiki/api-reference/message-content) and [`MiscMessageGenerationOptions`](https://baileys.wiki/api-reference/send-options).

## Related

* [Receive messages](https://baileys.wiki/messaging/receiving-messages.md)
* [Delivery and retries](https://baileys.wiki/concepts/message-delivery.md): what happens after you send
* [Account limits](https://baileys.wiki/features/account-limits.md): how many new chats you may start


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.