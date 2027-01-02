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

# Polls and events

> Send polls, quizzes and events, vote and answer, and count what people chose.

## Send a poll

Give the poll a name, the options and how many options a person can pick:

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

| Field | What it does |
| - | - |
| `selectableCount` | How many options a person can pick. `0` means as many as they like. |
| `toAnnouncementGroup` | Set it to `true` when you post in the announcement group of a community. |
| `allowAddOption` | Lets other people [add options](#add-a-poll-option). |
| `hideParticipantName` | Asks the apps to hide who voted. Baileys still gives you the voters, so hide them yourself if you show the results. |

WhatsApp is still rolling out the last two. In an account that doesn't have them yet, WhatsApp Web says that the message couldn't load instead of showing the poll. If everyone has to see it, leave both out. With either of them, Baileys sends a `pollCreationMessageV6`, except in announcement groups, which keep `pollCreationMessageV2`.

The apps may not show a poll that breaks their limits: 2 to 12 different options of up to 100 characters, and a name of up to 255. Baileys logs a warning and still sends it. Call `validatePoll` to check a poll first:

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

`sendMessage` throws a `Boom` error with status 400 if an image poll doesn't have one valid hash for each option, if a quiz is invalid, or if `selectableCount` is out of range.

### Image poll

Set `contentType: 'IMAGE'` and give the SHA-256 digest of each image in `optionImageHashes`. Then send each image with a `MEDIA_POLL` association. Use the option name as its caption. WhatsApp Web uses each image's SHA-256 digest to match it to the option at the same position in `values`.

WhatsApp Web only shows image polls in channels. In individual chats and groups, it says that the message couldn't load and asks people to open it on their phone.

```typescript theme={null}
import { createHash } from 'node:crypto'

const values = ['Red', 'Blue']
const images = [red, blue] // Buffers containing the files to send
const poll = await sock.sendMessage(jid, {
    poll: {
        name: 'Color?',
        values,
        contentType: 'IMAGE',
        optionImageHashes: images.map(image => createHash('sha256').update(image).digest())
    }
})
if (poll) {
    await sock.sendMessage(jid, { image: red, caption: 'Red', association: { type: 'MEDIA_POLL', parent: poll } })
    await sock.sendMessage(jid, { image: blue, caption: 'Blue', association: { type: 'MEDIA_POLL', parent: poll } })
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

## Vote in a poll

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

## Add a poll option

In a group, you can add an option to a poll. Pass the key of the poll and the name of the option:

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

Other people's options only show when the poll was created with `allowAddOption: true`. Whoever created the poll can always add options. In an individual chat, `sendMessage` throws a 400 error.

## Count the votes

Votes and added options arrive in `messages.update`, with the key of the poll. Put them on the poll you stored, and let `getAggregateVotesInPollMessage` count:

```typescript theme={null}
import {
  getAggregateVotesInPollMessage,
  updateMessageWithPollAddOption,
  updateMessageWithPollUpdate,
  type WAMessage
} from 'baileys'

const polls = new Map<string, WAMessage>()

sock.ev.on('messages.update', updates => {
  for (const { key, update } of updates) {
    const poll = polls.get(key.id!)
    if (!poll) continue

    if (update.pollAddOption) {
      updateMessageWithPollAddOption(poll, update.pollAddOption)
    }

    for (const pollUpdate of update.pollUpdates ?? []) {
      updateMessageWithPollUpdate(poll, pollUpdate)
    }

    if (update.pollAddOption || update.pollUpdates) {
      const results = getAggregateVotesInPollMessage(poll, sock.user?.id)
      console.log(results)
    }
  }
})
```

The result is a list like `[{ name: 'Option 1', voters: ['1234@s.whatsapp.net'] }]`.

* A new vote replaces the person's old one, and a vote with no options removes it. An older vote that arrives late is ignored, unless the newer one was a vote with no options. `updateMessageWithPollUpdate` doesn't keep the time of a removed vote. If you need that case covered, store the voter's latest `senderTimestampMs` yourself.
* `vote.selectedOptions` holds SHA-256 hashes of the option names, not the names. In an image poll it holds the `optionHash` of each option as bytes.
* `update.pollAddOption.addOption?.optionName` is the name of an added option. Without `updateMessageWithPollAddOption`, votes for it count as `'Unknown'`. If you store the added names separately, pass them as the third argument: `getAggregateVotesInPollMessage(poll, sock.user?.id, addedOptionNames)`.
* When `getMessage` returns the poll, Baileys drops an added option if the message is not a poll, or if someone else than the creator adds one without `allowAddOption: true`.
* Votes that came with [history sync](https://baileys.wiki/concepts/history-sync.md) are already on the stored message, in `pollUpdates`.

## Send an event

An event needs a name and a start date. Everything else is optional:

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

* `call: 'audio'` or `'video'` attaches a call link, which Baileys creates with `sock.createCallLink`. If WhatsApp returns no link, Baileys logs a warning and sends the event without one.
* `reminderOffsetSec` asks guests' phones to remind them that many seconds before the start. `sendMessage` throws if it is not a whole number, 0 or more.
* `validateEvent` checks an event like `validatePoll` checks a poll. The apps accept a name of up to 100 characters, and up to 2048 for the description and for the name and address of the location.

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

Only the person who created an event can edit or cancel it.

## Answer an event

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

## Read the answers

Answers arrive in `messages.update`, with the key of the event. To keep a guest list, put them on the event you stored and count them:

```typescript theme={null}
import { getAggregateResponsesInEventMessage, updateMessageWithEventResponse, type WAMessage } from 'baileys'

// your stored event messages, by message id
const events = new Map<string, WAMessage>()

sock.ev.on('messages.update', updates => {
  for (const { key, update } of updates) {
    const event = events.get(key.id!)
    if (!event || !update.eventResponses) continue

    for (const response of update.eventResponses) {
      updateMessageWithEventResponse(event, response)
    }

    const results = getAggregateResponsesInEventMessage(event, sock.user?.id)
    // [{ response: 'GOING', responders: ['1234@s.whatsapp.net'] }, { response: 'NOT_GOING', ... }, ...]
    console.log(results)
  }
})
```

This keeps one answer per person and ignores an older one that arrives late. Answers that came with history sync are already on the stored message, in `eventResponses`.

To react to each answer as it comes in, read `response` yourself. The choice is `GOING`, `NOT_GOING`, `MAYBE` or `UNKNOWN`:

```typescript theme={null}
import { getKeyAuthor, proto } from 'baileys'

sock.ev.on('messages.update', updates => {
  for (const { key, update } of updates) {
    for (const entry of update.eventResponses ?? []) {
      // the entry carries `response`, the decrypted EventResponseMessage
      const { response } = entry as { response?: proto.Message.IEventResponseMessage }
      const choice = proto.Message.EventResponseMessage.EventResponseType[response?.response ?? 0]
      const who = getKeyAuthor(entry.eventResponseMessageKey, sock.user?.id)
      console.log(`${who} answered ${choice} to event ${key.id}`)
    }
  }
})
```

## Events with a link

Some events aren't messages: people open them through a link. `event.notification` reports what happens to them. Check `type` first. It decides which fields exist:

```typescript theme={null}
sock.ev.on('event.notification', event => {
  switch (event.type) {
    case 'invite':
    case 'update':
      console.log(event.name, 'starts at', event.startTimestamp, 'at', event.location?.name)
      break
    case 'rsvp':
      console.log(event.inviteeLid, 'answered', event.rsvpStatus)
      break
    case 'reminder':
      console.log(event.name, event.reminderType)
      break
    case 'delete':
      console.log(event.eventId, 'is gone:', event.deleteReason)
      break
    case 'invite-remove':
      console.log(event.actorLid, 'removed the invite of', event.removedLid)
      break
  }
})
```

`eventId` is always set. Every other field can be missing. Times are in Unix seconds, except `updatedTimestampUsec`, which is in microseconds. `rsvpStatus` is `'going'`, `'maybe'`, `'notGoing'` or `'noResponse'`, `reminderType` is `'eventStarted'` or `'eventStartingSoon'`, and `deleteReason` is `'deletedByHost'` or `'expired'`.

## Good to know

* Votes, answers, added options and event edits are encrypted with the secret of the poll or event. Baileys stores that secret when it sees the message. For one it has not seen, implement [`getMessage`](https://baileys.wiki/concepts/message-delivery#getmessage) or pass `messageSecret` yourself.
* If a vote never arrives, see [When one doesn't decrypt](https://baileys.wiki/advanced/encrypted-addons.md#when-one-doesnt-decrypt).


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.