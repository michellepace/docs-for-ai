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

# Privacy

> Block users, control last-seen, read receipts, and default disappearing mode.

Baileys gives you programmatic access to the same privacy controls available in the WhatsApp app. You can block and unblock contacts, fetch your current privacy configuration, and update individual visibility settings for your account.

## Block and unblock users

```typescript theme={null}
await sock.updateBlockStatus(jid, 'block')   // Block user
await sock.updateBlockStatus(jid, 'unblock') // Unblock user
```

You can pass a LID or a phone number JID. A LID is enough, even when you don't know the person's phone number. For a phone number, Baileys looks up the LID and throws a 400 error when it can't find it.

## Fetch all privacy settings

Baileys keeps the result until the socket disconnects. Pass `true` to fetch it again.

> [tab] Android
>
> ![The privacy settings, such as last seen, profile picture, read receipts and groups](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-settings/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=b47bfdbb34a84e2fa423b8a7741ff7ff)

> [tab] Web
>
> ![The privacy settings, such as last seen, profile picture, read receipts and groups](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-settings/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=87c7e8bf9f2c5e5c1933e6cb0a48b6d6)

Privacy settings

```typescript theme={null}
const privacySettings = await sock.fetchPrivacySettings(true)
console.log(privacySettings.last, privacySettings.online, privacySettings.readreceipts)
```

## Fetch your block list

Returns an array of JIDs you have blocked.

> [tab] Web
>
> ![The list of blocked contacts with one person in it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-blocked/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=dca65a351b248dafac1a053aa4c88390)

Blocked contacts

```typescript theme={null}
const response = await sock.fetchBlocklist()
console.log(response)
```

Baileys fetches the block list when the socket connects, unless you set `fireInitQueries: false`. When you block or unblock someone, here or on another device, Baileys emits `blocklist.update` with one JID per event:

```typescript theme={null}
sock.ev.on('blocklist.update', ({ blocklist, type }) => {
  // type is 'add' (blocked) or 'remove' (unblocked)
  console.log(type, blocklist)
})
```

`fetchBlocklist` emits `blocklist.set` with the full list. Baileys also calls it when the connection opens.

## Update last seen privacy

Controls who can see the last time you were active on WhatsApp.

> [tab] Android
>
> ![The choices for who can see when you were last seen and when you are online](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-last-seen/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=767893bbb246f1939cc14ec7042630f0)

> [tab] Web
>
> ![The choices for who can see when you were last seen and when you are online](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-last-seen/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=2d770df2735041109a8d6a42a3f17fde)

Last seen and online

```typescript theme={null}
const value = 'all' // 'contacts' | 'contact_blacklist' | 'none'
await sock.updateLastSeenPrivacy(value)
```

| Value | Who can see your last seen |
| - | - |
| `'all'` | Everyone |
| `'contacts'` | Your contacts only |
| `'contact_blacklist'` | Your contacts except people you exclude |
| `'none'` | Nobody |

## Update online privacy

Controls who can see when you are currently online.

```typescript theme={null}
const value = 'all' // 'match_last_seen'
await sock.updateOnlinePrivacy(value)
```

| Value | Who can see your online status |
| - | - |
| `'all'` | Everyone |
| `'match_last_seen'` | Same audience as your last seen setting |

## Update profile picture privacy

Controls who can view your profile photo.

```typescript theme={null}
const value = 'all' // 'contacts' | 'contact_blacklist' | 'none'
await sock.updateProfilePicturePrivacy(value)
```

| Value | Who can see your profile picture |
| - | - |
| `'all'` | Everyone |
| `'contacts'` | Your contacts only |
| `'contact_blacklist'` | Your contacts except people you exclude |
| `'none'` | Nobody |

## Update about privacy

Controls who can see your About text. `updateStatusPrivacy` sets the `status` privacy category, which is the About text, not Status updates. For those, see [Share a Status with a list](https://baileys.wiki/features/broadcasts-stories.md#share-a-status-with-a-list).

```typescript theme={null}
const value = 'all' // 'contacts' | 'contact_blacklist' | 'none'
await sock.updateStatusPrivacy(value)
```

| Value | Who can see your About text |
| - | - |
| `'all'` | Everyone |
| `'contacts'` | Your contacts only |
| `'contact_blacklist'` | Your contacts except people you exclude |
| `'none'` | Nobody |

## Update read receipts privacy

Controls whether your read receipts (blue ticks) are sent.

```typescript theme={null}
const value = 'all' // 'none'
await sock.updateReadReceiptsPrivacy(value)
```

| Value | Behavior |
| - | - |
| `'all'` | Send read receipts to everyone |
| `'none'` | Disable read receipts |

> [!NOTE]
>
> When you disable read receipts, you also stop receiving them from others.

## Update groups add privacy

Controls who can add you to groups without your approval.

> [tab] Android
>
> ![The choices for who can add you to groups](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-groups/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=c40a713613e1acfd092812a5ee35344c)

> [tab] Web
>
> ![The choices for who can add you to groups](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-groups/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=481d4a7068d3047278461b533f4709ce)

Groups

```typescript theme={null}
const value = 'all' // 'contacts' | 'contact_blacklist'
await sock.updateGroupsAddPrivacy(value)
```

| Value | Who can add you to groups |
| - | - |
| `'all'` | Anyone |
| `'contacts'` | Your contacts only |
| `'contact_blacklist'` | Your contacts except people you exclude |

## Exclude people from a setting

The value `'contact_blacklist'` means "My contacts except…". `fetchPrivacyExceptions` returns the people a setting leaves out, and `updatePrivacyExceptions` adds or removes some of them:

```typescript theme={null}
const current = await sock.fetchPrivacyExceptions('last')
console.log(current.users.map(user => user.id))

const updated = await sock.updatePrivacyExceptions(current, {
  add: [jidToExclude],
  remove: [jidToAllowAgain]
})
```

| Category | Setting |
| - | - |
| `'last'` | Last seen |
| `'profile'` | Profile picture |
| `'status'` | About |
| `'groupadd'` | Who can add you to groups |

The update also sets the privacy setting to `'contact_blacklist'`. Pass `updated` to the next change.

If another device changed the list after you read it, nothing is saved and Baileys throws a `Boom` error with status code 409. Fetch the list again and retry.

## Update default disappearing message mode

Sets the default timer applied to new chats you start. Pass `0` to disable disappearing messages by default.

```typescript theme={null}
const ephemeral = 86400
await sock.updateDefaultDisappearingMode(ephemeral)
```

| Duration | Seconds |
| - | - |
| Off | `0` |
| 24 hours | `86400` |
| 7 days | `604800` |
| 90 days | `7776000` |

> [!TIP]
>
> This default applies to new chats only. It does not retroactively change existing conversations.

To read the current default, use `fetchDefaultDisappearingMode`. A `duration` of `0` means off:

```typescript theme={null}
const { duration, timestamp } = await sock.fetchDefaultDisappearingMode()
console.log('timer in seconds:', duration, 'set at:', timestamp)
```

Baileys saves the answer in the credentials as `accountSettings.defaultDisappearingMode`. It also does this when you change the timer on another device.

## Update who can message you

```typescript theme={null}
await sock.updateMessagesPrivacy('contacts') // or 'all'
```

## Update who can call you

> [tab] Android
>
> ![The switch that silences unknown callers](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-calls/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=0544daf2caee2696af1fe384b03f5d59)

> [tab] Web
>
> ![The switch that silences unknown callers](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/screen-privacy-calls/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=9dd2c0400b0cb5bf2b550a4fb0304367)

Calls

```typescript theme={null}
await sock.updateCallPrivacy('known') // or 'all'
```

`'known'` limits calls to people you know. `'all'` allows everyone.

## Report a chat

`reportChat` reports a person or a group to WhatsApp. WhatsApp can read the messages you pass, so ask the person who uses your app before you send them:

```typescript theme={null}
const { reportId } = await sock.reportChat(jid, { messages: [message] })
console.log('report', reportId)
```

* Pass up to 210 messages from that chat. You can't report your own messages.
* Pass an empty `messages` list to report the chat without showing any message.
* Baileys never adds messages by itself. It leaves out quoted messages and the encryption secrets of the ones you pass.
* Photos, videos and other media go with their own key, as in WhatsApp Web, so WhatsApp can open them.
* Reporting doesn't block the person, leave the group or delete the chat. Use `updateBlockStatus` to block.

`reportId` is missing when WhatsApp gives no ID.

## Read notices from WhatsApp

WhatsApp shows some notices to the account, such as new terms. `fetchAccountDisclosures` lists them. `account.notice` fires when their state changes on another device:

```typescript theme={null}
for (const notice of await sock.fetchAccountDisclosures()) {
  console.log(notice.id, notice.type, notice.stage)
}

sock.ev.on('account.notice', notices => {
  for (const notice of notices) {
    console.log(notice.id, 'accepted:', notice.accepted)
  }
})
```

`stage` is a number that says how far the notice got. `AccountNoticeStage` names the known values. Baileys only reads notices. Accept them in WhatsApp on your phone.

## Turn on advanced chat privacy

Advanced chat privacy stops people from exporting a chat, saving its media automatically and using its messages with Meta AI. It applies to both sides of a one-to-one chat:

> [tab] Web
>
> ![The notices that advanced chat privacy was turned on and then off](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/limit-sharing-off/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=4c1ff5849d5511dce6d287be63136789)

Turned on, then off

```typescript theme={null}
await sock.sendMessage(jid, { limitSharing: true })
```

To turn it off again, send `{ limitSharing: false }`. Everyone in the chat sees a notice that it changed.

## Disable link previews

`updateDisableLinkPreviewsPrivacy` turns off the link previews WhatsApp generates on your devices. It is an app state setting and does not change link previews that Baileys generates when you send a message.

```typescript theme={null}
await sock.updateDisableLinkPreviewsPrivacy(true)
```

Changes made on another device arrive as `settings.update` with `setting: 'disableLinkPreviews'`.


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.