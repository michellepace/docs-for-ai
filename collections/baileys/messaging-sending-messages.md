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

> Text, links, contacts, locations, reactions, polls, and pins via `sock.sendMessage`.

Every message in Baileys goes through a single method: `sock.sendMessage(jid, content, options?)`. The `jid` is the WhatsApp ID of the recipient, `content` is an `AnyMessageContent` object describing the message type, and the optional `options` parameter accepts `MiscMessageGenerationOptions` for things like quoting, disappearing messages, and timestamps.

```typescript theme={null}
await sock.sendMessage(jid, content, options)
```

> [!NOTE]
>
> See the full list of content types in the [AnyMessageContent type alias](https://baileys.wiki/docs/api/type-aliases/AnyMessageContent/) and all available options in the [MiscMessageGenerationOptions type alias](https://baileys.wiki/docs/api/type-aliases/MiscMessageGenerationOptions/).

## Send options and return value

`sendMessage` returns the `WAMessage` it sent. Store it like any other message: you need its `key` to edit, delete, pin or quote it, and [`getMessage`](https://baileys.wiki/concepts/data-store) needs its content when a recipient asks for a retry. The only call that returns `undefined` is changing the disappearing message timer of a group.

The third argument holds the options for this message only:

| Option | What it does |
| - | - |
| `quoted` | The message to reply to. |
| `ephemeralExpiration` | Makes the message disappear after this many seconds. See [Disappearing messages](#disappearing-messages). |
| `ephemeralSettingTimestamp`, `disappearingMode` | When the chat's timer was set, and by whom. See [Copy the chat's timer](#copy-the-chats-timer). |
| `scheduledTimestamp` | Has WhatsApp post the message later. See [Scheduled message](#scheduled-message). |
| `messageId` | Uses your own message ID, so you can save it before you send. Create it with `generateMessageIDV2`. |
| `timestamp` | The `Date` to put on the returned message. The default is now. |
| `useCachedGroupMetadata` | Set it to `false` to fetch the group's members from WhatsApp instead of using your [`cachedGroupMetadata`](https://baileys.wiki/concepts/socket-config#cachedgroupmetadata). |
| `mediaUploadTimeoutMs` | See [Upload timeout](https://baileys.wiki/messaging/media-messages.md#upload-timeout). |
| `groupStatus`, `statusJidList`, `statusMentions`, `statusAudience`, `backgroundColor`, `font` | Options for Status. See [Broadcasts and stories](https://baileys.wiki/features/broadcasts-stories.md). |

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

## Non-media messages

### Text message

The simplest message sends a plain string in the `text` field.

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

### Quote / reply

Pass the original `WAMessage` object as `quoted` in the options to thread a reply beneath it. This works with every message type. A channel post can only quote a post from the same channel, so Baileys leaves out a quote from another chat.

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

### Mention a user

Include the `@number` mention in the text and list the full JIDs in `mentions`. The `@` prefix in the text is optional but recommended so WhatsApp highlights the mention in the UI.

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

Baileys copies `mentions` into the message's `contextInfo.mentionedJid` exactly as you pass them. It does not convert between phone number JIDs and LIDs, so you can list the participant IDs you get from `groupMetadata`, whichever form they take. See [JIDs](https://baileys.wiki/concepts/jids.md) for the difference.

### Mention everyone in a group

Set `mentionAll: true` to mention every member of a group without listing their JIDs. Baileys marks the message with `contextInfo.nonJidMentions` instead of adding JIDs to `mentionedJid`. Add `@all` to the text so readers can see the mention, as in the example below.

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

### Mention a group

List the group in `groupMentions` and write `@` and its JID in the text. People see the name you give in `groupSubject`, and can open the group. Use it for other groups of the same community.

```typescript theme={null}
await sock.sendMessage(jid, {
    text: 'Questions go to @120363000000000001@g.us',
    groupMentions: [{ groupJid: '120363000000000001@g.us', groupSubject: 'Support' }]
})
```

`groupMentions` also works with captions and edits.

### Message Meta AI

Send a direct prompt to Meta AI by passing `META_AI_BOT_JID` (`'867051314767696@bot'`) as the recipient, or invoke it inline inside a normal 1:1 chat or group by listing `META_AI_BOT_JID` in `mentions`.

```typescript theme={null}
import { META_AI_BOT_JID } from 'baileys'

// Direct chat with Meta AI
await sock.sendMessage(META_AI_BOT_JID, {
    text: 'Explain Noise Protocol in two sentences'
})

// Inline mention in a 1:1 chat or group
await sock.sendMessage(chatOrGroupJid, {
    text: '@867051314767696 what is the capital of Japan?',
    mentions: [META_AI_BOT_JID]
})
```

Baileys generates the 32-byte `messageSecret`, stores it for decrypting the reply, and attaches the `<bot>` stanza metadata automatically. On inline mentions, the bot receives its own pairwise-encrypted copy with a derived `botMessageSecret` instead of the chat's raw secret, quoted context from non-bot messages is stripped so private chat history is not shared with the bot, and group sender keys are never sent to the bot. See [Meta AI replies](https://baileys.wiki/messaging/message-addons.md#meta-ai-replies) for how replies and streamed updates arrive.

### Forward a message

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

### Location message

Send a pin on the map by providing `degreesLatitude` and `degreesLongitude`.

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

To ask the recipient for their location instead, send `requestLocation`. Not every WhatsApp app shows it: WhatsApp Web can't, and some phones say that the message isn't supported. Ask in a normal text message too.

```typescript theme={null}
await sock.sendMessage(jid, { requestLocation: true })
```

### Contact message (vCard)

Build a vCard string and pass it with the contact's `displayName`.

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

To send several contacts in one message, add them to the array. The outer `displayName` is the title of the group of contacts:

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

### Reaction message

Pass the `key` of the message you want to react to. Use an empty string for `text` to remove an existing reaction.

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

#### React with a sticker

`stickerReaction` reacts with a sticker instead of an emoji. The sticker is a WebP file, as in a [sticker message](https://baileys.wiki/messaging/media-messages.md#sticker-message). Set `isAnimated: true` if it moves. To remove the reaction, delete the message you sent:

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

This works in individual chats and groups. In a group, the key needs the `participant` who wrote the message, as in every key from `messages.upsert`. WhatsApp Web shows a note in place of the sticker. Where sticker reactions aren't turned on yet, it shows a normal sticker in the chat.

To read the ones you receive, see [Sticker reactions](https://baileys.wiki/messaging/message-addons.md#sticker-reactions).

### Pin message

Pass the key of the message as `pin`, and set `type` to pin or unpin it. `time` sets how long the pin lasts, 24 hours by default.

| Duration | Seconds |
| - | - |
| 24 hours | 86400 |
| 7 days | 604800 |
| 30 days | 2592000 |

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

### Keep a message

In a chat with disappearing messages, `keep` saves a message for everyone and `unkeep` lets it disappear again.

> [tab] Web
>
> ![A message with a bookmark next to the time, in a chat with disappearing messages](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/keep/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=f1cc17ee9691421c154a54c08081104e)

Kept message

```typescript theme={null}
await sock.sendMessage(jid, { keep: message.key })

await sock.sendMessage(jid, { unkeep: message.key })
```

### Track pins and kept messages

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

### Poll message

Create a poll with a name, an array of option strings, and the number of options a voter can select. Set `toAnnouncementGroup` to `true` when posting to a community announcement group. Set `allowAddOption` to let other participants add options after the poll is created, or `hideParticipantName` to ask WhatsApp apps to hide voter names in poll results (Baileys still gives you the voters, so hide them yourself if you show the results); either option emits `pollCreationMessageV6` (except in community announcement groups, which keep `pollCreationMessageV2`).

WhatsApp is still rolling out both options. In an account that doesn't have them yet, WhatsApp Web says that the message couldn't load instead of showing the poll. If everyone has to see it, leave both options out.

> [tab] Android
>
> ![A poll with three options where people select one](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=8bdc169fb4b9d0faa4095a0b02ae94b7)

> [tab] Web
>
> ![A poll with three options where people select one](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=50e0e61f8182d37a9f5af9fcc1e4963c)

Poll

> [tab] Android
>
> ![A poll with three options where people select one or more](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-multiple/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=2be7533cc8ca03efc67f6f71564918b4)

> [tab] Web
>
> ![A poll with three options where people select one or more](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-multiple/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=0462bcec009736bea54aaf052e284b3b)

Poll with several answers

> [tab] Android
>
> ![A poll that says the names of the voters are hidden](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-anonymous/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=8523e1c2976e37c2e951c6a172d569f5)

> [tab] Web
>
> ![A poll that says the names of the voters are hidden](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-anonymous/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=dc82956bb117ed720178a976808ec87c)

Hidden names

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        poll: {
            name: 'My Poll',
            values: ['Option 1', 'Option 2'],
            selectableCount: 1,
            toAnnouncementGroup: false, // or true
            allowAddOption: true,
            hideParticipantName: false
        }
    }
)
```

For an image poll, set `contentType: 'IMAGE'`, supply the digests in `optionImageHashes`, and send each image with a `MEDIA_POLL` association. See the [image poll example](https://baileys.wiki/messaging/media-messages.md#image-poll).

> [!TIP]
>
> Poll votes are encrypted with the poll's message secret. Baileys decrypts them and emits them on `messages.update`. See [Poll votes](https://baileys.wiki/messaging/message-addons.md#poll-votes) to count them.

The WhatsApp apps may not show a poll that breaks their limits: 2 to 12 different options of up to 100 characters, and a name of up to 255. Baileys logs a warning and still sends it. `sendMessage` throws a `Boom` error with status 400 if an image poll doesn't have one valid hash for each option, if a quiz is invalid, or if `selectableCount` is out of range. Call `validatePoll` to check a poll first:

```typescript theme={null}
import { validatePoll } from 'baileys'

const poll = { name: 'My Poll', values: ['Option 1', 'Option 2'], selectableCount: 1 }
const problems = validatePoll(poll)
if (problems.length) {
    // with a single option: [{ field: 'values', problem: 'needs 2 to 12 options' }]
    console.log(problems)
} else {
    await sock.sendMessage(jid, { poll })
}
```

### Quiz

A quiz is a poll with one right answer. Set `correctAnswer` to the right option, written exactly as in `values`. WhatsApp offers quizzes in channels, so send it to a channel JID.

```typescript theme={null}
await sock.sendMessage(channelJid, {
    poll: {
        name: 'What is the capital of France?',
        values: ['Lyon', 'Paris', 'Nice'],
        correctAnswer: 'Paris'
    }
})
```

People pick one option in a quiz, so leave `selectableCount` out or set it to `1`. `allowAddOption` does not work with a quiz. Baileys throws a `Boom` error with status 400 if the answer is not one of the options.

To read a quiz you receive, get the poll from the message and check its type:

```typescript theme={null}
import { getPollCreationMessage, proto } from 'baileys'

const poll = getPollCreationMessage(message.message)
if (poll?.pollType === proto.Message.PollType.QUIZ) {
    console.log(poll.name, poll.correctAnswer?.optionName)
}
```

### Vote in a poll

Pass the key of the poll message and the names of the options you choose, exactly as they appear in the poll. A new vote replaces your earlier one, and an empty `selectedOptions` removes it.

> [tab] Android
>
> ![A poll in which one option is selected and has one vote](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-vote/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=4e686d0cc880a08961ad6f5ec197b5d9)

> [tab] Web
>
> ![A poll in which one option is selected and has one vote](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-vote/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=dbb03a8a9cc1f3114ee784ff504b4ceb)

Vote in a poll

```typescript theme={null}
await sock.sendMessage(jid, {
    pollVote: {
        key: message.key,
        selectedOptions: ['Option 1']
    }
})
```

Baileys encrypts the vote with the poll's message secret, which it stores when the poll arrives. Pass `messageSecret` yourself for a poll it has not seen. This works in individual chats and groups. For an image poll, pass the `optionHash` bytes of the options instead of their names.

### Event message

Create an event with a name and a start date. Other fields are optional. Set `call` to `'audio'` or `'video'` to attach a call link; Baileys creates it with `sock.createCallLink`.

> [tab] Android
>
> ![An event card with the date, the place and a Respond button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=7ce1a03a4e138ae6ddf59e52cb62ba4f)

> [tab] Web
>
> ![An event card with the date, the place and a Respond button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=79c205717515e03d53fda70fbe930587)

Event

> [tab] Android
>
> ![The open event with its description, date, place and guests](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event/android-light-open.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=7ff66fcb15d4d5f1bf20319486d3546b)

> [tab] Web
>
> ![The open event with its description, date, place and guests](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event/web-light-open.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=5b005827bc344ef279999357cb26db87)

Event details

```typescript theme={null}
const eventMsg = await sock.sendMessage(
    jid,
    {
        event: {
            name: 'Team sync',
            description: 'Weekly planning',
            startDate: new Date('2027-01-10T15:00:00Z'),
            endDate: new Date('2027-01-10T16:00:00Z'),
            location: { degreesLatitude: 0, degreesLongitude: 0, name: 'Office' },
            call: 'video',
            extraGuestsAllowed: true,
            reminderOffsetSec: 15 * 60
        }
    }
)
```

`reminderOffsetSec` asks guests' phones to remind them that many seconds before the event starts.

`validateEvent` checks an event like `validatePoll` checks a poll. The apps accept a name of up to 100 characters, and up to 2048 for the description and for the name and address of the location. `sendMessage` throws if `reminderOffsetSec` is not a whole number, 0 or more. If WhatsApp returns no call link, Baileys logs a warning and sends the event without one.

Responses are encrypted like poll votes. See [Event responses](https://baileys.wiki/messaging/message-addons.md#event-responses).

### Answer an event

Pass the key of the event message and your answer. `extraGuestCount` is optional and says how many people you bring along. Send another answer to change yours.

> [tab] Android
>
> ![An event card with two guests, where the button shows the answer Going](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event-going/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=e06cb037c2a909cc422d1df068eefa68)

> [tab] Web
>
> ![An event card with two guests, where the button shows the answer Going](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event-going/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=7ed3826fc91a2c6199326d9c45d95ee0)

Answered event

```typescript theme={null}
await sock.sendMessage(jid, {
    eventResponse: {
        key: message.key,
        response: 'going', // or 'notGoing', 'maybe'
        extraGuestCount: 1
    }
})
```

Baileys encrypts the answer with the event's message secret, which it stores when the event arrives. Pass `messageSecret` yourself for an event it has not seen.

### Edit or cancel an event

Pass the key of an event you created and all of its details, changed or not. The edit replaces the whole event, so a field you leave out is removed. Set `isCancelled: true` to cancel it.

> [tab] Web
>
> ![An event card with a new name and the Edited label, and a notice that it was updated](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event-edited/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=6337b5fe6e727574d4c385d8938e647f)

Edited event

> [tab] Web
>
> ![An event card that says the event was cancelled, and a notice about it](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/event-cancelled/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=fd75ef9892ed23e9e5aef100e205b08b)

Cancelled event

```typescript theme={null}
const details = {
    name: 'Team sync (moved)',
    description: 'Weekly planning',
    startDate: new Date('2027-01-10T16:00:00Z'),
    endDate: new Date('2027-01-10T17:00:00Z'),
    location: { degreesLatitude: 0, degreesLongitude: 0, name: 'Office' },
    joinLink: eventMsg?.message?.eventMessage?.joinLink ?? undefined,
    extraGuestsAllowed: true,
    reminderOffsetSec: 15 * 60
}

await sock.sendMessage(jid, { eventEdit: { key: eventMsg!.key, ...details } })

// cancel the event
await sock.sendMessage(jid, { eventEdit: { key: eventMsg!.key, ...details, isCancelled: true } })
```

Baileys encrypts the edit with the event's message secret. Only the event creator can edit or cancel an event. Pass `messageSecret` yourself if the event is not in Baileys' secret store or `getMessage`.

### Scheduled message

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

Recipients can't read the message until its time comes. Your copy is kept in [`scheduledMessageCache`](https://baileys.wiki/concepts/socket-config#scheduledmessagecache), and when WhatsApp posts it, Baileys emits it in `messages.upsert`. `unscheduleMessage` only works for messages sent from this socket while that cache still has them. See [scheduled messages](https://baileys.wiki/concepts/events.md#scheduled-messages) for the receiving side.

### Add a poll option

Adding an option is supported for group polls only; sending one to an individual chat throws a 400 error. Other participants' additions only display when the poll was created with `allowAddOption: true` (the poll creator can always add options). Add an option to an existing group poll by passing the poll message key. Baileys encrypts the option with the poll message secret, looking it up from the stored poll; pass `messageSecret` yourself when the poll is not in the store. See [Poll add options](https://baileys.wiki/messaging/message-addons.md#poll-add-options) for receiving added options and counting votes on them.

> [tab] Android
>
> ![A poll with a fourth option and the Edited label](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-add-option/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=8eff9c8d02dfbf363771905db4c77dbb)

> [tab] Web
>
> ![A poll with a fourth option and the Edited label](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/poll-add-option/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=36ba0b80b2598e90d67885ac07e4953f)

Added option

```typescript theme={null}
await sock.sendMessage(jid, {
    addPollOption: {
        key: message.key,
        optionName: 'New option'
    }
})
```

### Phone number request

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

### Group invite message

Send an in-chat group invite card with `groupInvite`, using the `inviteCode` and `inviteExpiration` (Unix seconds) returned in a `403` `add_request` result from `groupParticipantsUpdate`.

> [tab] Web
>
> ![An invitation with the name of the group and a button to join](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/group-invite/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=9033e10586a1636a9eb905af8a2f586e)

Group invite

```typescript theme={null}
await sock.sendMessage(userJid, {
    groupInvite: {
        jid: groupJid,
        subject: 'My Group',
        inviteCode,
        inviteExpiration,
        text: 'Join my WhatsApp group'
    }
})
```

See [Send a group invite message](https://baileys.wiki/features/groups.md#send-a-group-invite-message) for reading `inviteCode` and `inviteExpiration` from `groupParticipantsUpdate`.

## Link previews

By default, WhatsApp Web does not generate link previews. Baileys can generate them for you, but you must first install the optional dependency:

```bash theme={null}
yarn add link-preview-js
```

Once installed, send a message with a URL in the `text` field — Baileys detects the URL automatically and fetches preview metadata.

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

Or write the preview yourself. This needs no extra dependency, and `matched-text` must be the URL as it appears in `text`:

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

`getUrlInfo(url)` returns the same object for a URL, so you can fetch it once and reuse it. It only fetches public addresses and rejects local and private ones. For a large image in the preview, see [`generateHighQualityLinkPreview`](https://baileys.wiki/concepts/socket-config#generatehighqualitylinkpreview).

## Disappearing messages

Send a protocol message to enable or disable disappearing messages in a chat, or attach `ephemeralExpiration` to any individual message to make only that message disappear.

| Duration | Seconds |
| - | - |
| Remove | 0 |
| 24 hours | 86400 |
| 7 days | 604800 |
| 90 days | 7776000 |

**1. Enable disappearing messages for a chat**

> [tab] Web
>
> ![The notice that disappearing messages were turned on](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/disappearing-on/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=c5b443bd0911eea5c50be2a961cc1b73)

Turned on

> [tab] Android
>
> ![The setting for disappearing messages in a chat, with 24 hours, 7 days, 90 days and off](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-chat-disappearing/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=8d7dc5e321b3792283cf1fcc607a0f45)

> [tab] Web
>
> ![The setting for disappearing messages in a chat, with 24 hours, 7 days, 90 days and off](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-chat-disappearing/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=497af7dbb8a2a5f1060216e09d9925ef)

Setting

```typescript theme={null}
// turn on disappearing messages
await sock.sendMessage(
    jid,
    // this is 1 week in seconds -- how long you want messages to appear for
    { disappearingMessagesInChat: WA_DEFAULT_EPHEMERAL }
)
```

**2. Send a single disappearing message**

```typescript theme={null}
// will send as a disappearing message
await sock.sendMessage(jid, { text: 'hello' }, { ephemeralExpiration: WA_DEFAULT_EPHEMERAL })
```

**3. Disable disappearing messages for a chat**

> [tab] Android
>
> ![The notices that disappearing messages were turned on and then off](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/disappearing-off/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=1646b7bac139dc2f140cb845a2b558e3)

> [tab] Web
>
> ![The notices that disappearing messages were turned on and then off](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/disappearing-off/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=5d17d0eacf2934455b653f0f9d3437ef)

Turned off

```typescript theme={null}
// turn off disappearing messages
await sock.sendMessage(
    jid,
    { disappearingMessagesInChat: false }
)
```

> [!NOTE]
>
> `sock.fetchDisappearingDuration(jid)` queries a contact's default disappearing-message setting for new chats, not the timer configured on an existing conversation. For an existing 1:1 chat, read `ephemeralExpiration` from the chats in `messaging-history.set` and `chats.upsert`, keep it current with `chats.update`, and pass it as `ephemeralExpiration` when sending. For a group, read `ephemeralDuration` from `sock.groupMetadata(jid)`.

### Copy the chat's timer

WhatsApp's apps also send when the timer was set and who set it. The recipient's app can then tell which setting is newer. If you store your chats, pass all three values:

```typescript theme={null}
import { toNumber } from 'baileys'

await sock.sendMessage(jid, { text: 'hello' }, {
    ephemeralExpiration: chat.ephemeralExpiration ?? 0,
    ephemeralSettingTimestamp: chat.ephemeralSettingTimestamp ? toNumber(chat.ephemeralSettingTimestamp) : undefined,
    disappearingMode: chat.disappearingMode ?? undefined
})
```

A timer of `0` with a timestamp says that the timer was turned off at that time.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.