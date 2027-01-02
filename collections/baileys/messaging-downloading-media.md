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

# Download media

> Save photos, videos and other files you receive, also from quotes, channels and sticker packs.

A message holds only a link and a key for its file. `downloadMediaMessage` fetches the file and decrypts it. This handler saves every photo:

```typescript theme={null}
import { createWriteStream } from 'fs'
import { pipeline } from 'stream/promises'
import { downloadMediaMessage, extractMessageContent, getContentType } from 'baileys'

sock.ev.on('messages.upsert', async ({ messages }) => {
    for (const m of messages) {
        if (!m.message) continue
        // finds the media inside disappearing, view-once and other wrapped messages
        const content = extractMessageContent(m.message)
        const messageType = getContentType(content) // 'imageMessage', 'videoMessage', etc.

        if (messageType === 'imageMessage') {
            const stream = await downloadMediaMessage(
                m,
                'stream', // can be 'buffer' too
                { },
                {
                    logger,
                    // pass this so that Baileys can request a re-upload of expired media
                    reuploadRequest: sock.updateMediaMessage
                }
            )
            // waits for the whole file and throws if the download fails or the file is corrupt
            await pipeline(stream, createWriteStream('./my-download.jpeg'))
        }
    }
})
```

The second argument is `'stream'` or `'buffer'`. Use a stream for large files. A `Buffer` keeps the whole file in memory.

On a connected socket, call the method on `sock`. It takes the same arguments, and uses the media host WhatsApp assigned to you and the socket's proxy settings:

```typescript theme={null}
const buffer = await sock.downloadMediaMessage(
    m,
    'buffer',
    {},
    { logger, reuploadRequest: sock.updateMediaMessage }
)
```

## Files that have expired

WhatsApp deletes files from its servers after a while. The download then fails with `404` or `410`. With `reuploadRequest: sock.updateMediaMessage`, as above, Baileys asks your phone to upload the file again and retries. This works if a device still has the file.

You can also ask for it yourself:

```typescript theme={null}
await sock.updateMediaMessage(msg)
```

## Download quoted media

`downloadContentFromMessage` takes the media object itself, so it also works for a quoted message. The second argument is the media type: `'image'`, `'video'`, `'audio'`, `'document'`, `'sticker'` and so on.

```typescript theme={null}
import { extractMessageContent } from 'baileys'

const quoted = m.message?.extendedTextMessage?.contextInfo?.quotedMessage
const image = extractMessageContent(quoted)?.imageMessage
if (image) {
    const stream = await sock.downloadContentFromMessage(image, 'image')
}
```

Pass `{ startByte, endByte }` as the third argument to download part of a file. Baileys checks that a file is intact at the end of a full download, so the stream throws if it isn't. It can't check a partial download.

## Files from channels

Channel posts work the same way. WhatsApp stores their media without encryption, so Baileys downloads the file as it is and checks it against `fileSha256`. A channel file that has expired can't be uploaded again, so the download throws the `404` or `410` error. If you call `downloadContentFromMessage` for a channel post yourself, pass `allowUnencrypted: true`.

## Read a sticker pack

A sticker pack arrives as one archive. Download it and pass it to `readStickerPack` to get the stickers:

```typescript theme={null}
import { normalizeMessageContent, readStickerPack } from 'baileys'

sock.ev.on('messages.upsert', async ({ messages }) => {
    for (const msg of messages) {
        const received = normalizeMessageContent(msg.message)?.stickerPackMessage
        if (!received) continue

        const archive = await sock.downloadMediaMessage(msg, 'buffer', {})
        const pack = await readStickerPack(archive, received)
        for (const sticker of pack.stickers) {
            console.log(pack.name, sticker.mimetype, sticker.emojis, sticker.data.length)
        }
    }
})
```

The pack has the `name`, `publisher`, `packId`, `description` and `cover` of the original. Each sticker has its image in `data`, its `emojis`, its `accessibilityLabel`, and tells whether it `isAnimated` or `isLottie`.

Baileys unpacks the archive in memory, with the same limits as WhatsApp Web, and gives you at most 60 stickers. An archive that can't be unpacked, holds no stickers or is over a limit throws a `Boom` error with status 400. The limits apply to the downloaded archive: the download itself has no size limit, and `'buffer'` keeps all of it in memory.

To send the result again as `stickerPack`, it needs a `name`, a `publisher`, a `cover` and no Lottie stickers. Its `packId` has to be valid, or left out. The other limits for [sending a pack](https://baileys.wiki/messaging/media-messages.md#sticker-pack) apply too, so not every pack you can read can be sent.

## Related

* [Receive messages](https://baileys.wiki/messaging/receiving-messages.md): find the media in a message
* [Send media](https://baileys.wiki/messaging/media-messages.md)


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.