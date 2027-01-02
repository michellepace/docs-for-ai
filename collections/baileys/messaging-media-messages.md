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

# Send media

> Send photos, videos, audio, voice notes, documents, stickers and albums.

Pass a file where the content has its type, such as `image` or `video`. A file can be a link, a local path, a stream or a `Buffer`:

```typescript theme={null}
type WAMediaUpload = Buffer | { url: URL | string } | { stream: Readable }
```

Prefer `{ url }` or `{ stream }` for large files. Baileys then encrypts and uploads the file piece by piece, without holding all of it in memory. Making a waveform for a voice note still reads the whole file, so pass your own `waveform` for a long one.

To save a file you received, see [Download media](https://baileys.wiki/messaging/downloading-media.md).

## Photo

> [tab] Android
>
> ![A photo of a mug with a caption](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/image/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=c06458ee2d19e54f4d0124961e93e655)

> [tab] Web
>
> ![A photo of a mug with a caption](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/image/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=0232d0f7077c2fc36d44140a9f818db7)

Image

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        image: {
            url: './Media/ma_img.png'
        },
        caption: 'hello word'
    }
)
```

If the image carries them, pass `qrUrl` for the URL behind its QR code and `annotations` for interactive overlays (such as tap areas on a status). Baileys forwards both as given; it does not scan the image or create annotations.

## Video

`ptv: true` sends the video as a round video note:

> [tab] Android
>
> ![A video with a play button and its length](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/video/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=ed5af6a20d5abbbd877fd69e3103e57e)

> [tab] Web
>
> ![A video with a play button and its length](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/video/web-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=a0017d4c5564053d3931aa1a218c9da1)

Video

> [tab] Android
>
> ![A round video with a play button and its length](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/video-note/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=b3d7493d2523656c2eb9385a60d45c4c)

> [tab] Web
>
> ![A round video with a play button and its length](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/video-note/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=4e8cc0161e0ba5c10a5ac8be62318821)

Video note

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        video: {
            url: './Media/ma_gif.mp4'
        },
        caption: 'hello word',
        ptv: false // if set to true, will send as a `video note`
    }
)
```

Baileys reads `seconds`, `width` and `height` from the MP4 or MOV file when you leave them out, so the recipient sees the duration and the right bubble shape before the video downloads. It doesn't need `ffmpeg` for this. Values you pass are kept. If the file can't be parsed, the video is sent without them. This works for video notes too, and they keep their thumbnail.

Videos accept `annotations` the same way images do.

## GIF

WhatsApp doesn't support `.gif` files. Send an `.mp4` video with `gifPlayback: true`:

Pass `gifAttribution` to credit the source (`1` GIPHY, `2` Tenor, `3` Klipy); without it, Baileys sends `0` (none), like WhatsApp Web. `accessibilityLabel` carries the provider's description of the GIF.

> [tab] Android
>
> ![A GIF with the GIF label](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/gif/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=4e771b1ad46fc39360123b6ca65f0b2b)

> [tab] Web
>
> ![A GIF with the GIF label](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/gif/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=437fce0db666672961fd4dcd1b26b34f)

GIF

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        video: fs.readFileSync('Media/ma_gif.mp4'),
        caption: 'hello word',
        gifPlayback: true
    }
)
```

## View-once media

Add `viewOnce: true` to a photo, video or voice note. The recipient can open a photo or video once, or play a voice note once.

> [tab] Android
>
> ![A photo that opens once, shown as a small label](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/view-once-image/android-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=b104da185ee9ee0bda913d902aa149b2)

> [tab] Web
>
> ![A photo that opens once, shown as a small label](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/view-once-image/web-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=ec7d02efd4e1a923c9714f86ad536dd4)

View-once photo

> [tab] Android
>
> ![A voice note that plays once, shown as a small label](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/view-once-voice/android-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=23a6eddb5a600610ef5e0376d3507b44)

> [tab] Web
>
> ![A voice note that plays once, shown as a small label](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/view-once-voice/web-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=387c03d5fe198522db2620e5434b9e52)

Voice note that plays once

> [tab] Android
>
> ![A video that opens once](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/view-once-video/android-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=4ad41e5b0574d3bdfb960439de672ce7)

> [tab] Web
>
> ![A video that opens once](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/view-once-video/web-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=d5614d6016c305fbe0c158756cb1f4c0)

View-once video

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        image: {
            url: './Media/ma_img.png'
        },
        viewOnce: true,
        caption: 'hello word'
    }
)
```

## Album

Send the album first, with the number of photos and videos. Then send each file with a `MEDIA_ALBUM` association:

> [tab] Android
>
> ![Three photos and a video grouped in one message](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/album/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=1b71a1240cdbde1a0f3cd3bd8fdd47b4)

> [tab] Web
>
> ![Three photos and a video grouped in one message](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/album/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=cd24c3ece7f37bb65066b062361049d7)

Album

```typescript theme={null}
const album = await sock.sendMessage(jid, {
    album: { expectedImageCount: 1, expectedVideoCount: 1 }
})
if (album) {
    await sock.sendMessage(jid, { image: photo, association: { type: 'MEDIA_ALBUM', parent: album } })
    await sock.sendMessage(jid, { video: clip, association: { type: 'MEDIA_ALBUM', parent: album } })
}
```

## HD and HEVC copies

To offer a better copy of a photo or video, send the standard file first and then the HD file with an `'HD'` association:

```typescript theme={null}
const sent = await sock.sendMessage(jid, { image: standardFile })
if (sent) {
    await sock.sendMessage(jid, { image: hdFile, association: { type: 'HD', parent: sent } })
}
```

For a second copy of a video encoded in HEVC, use `HEVC_VIDEO_DUAL_UPLOAD`:

```typescript theme={null}
const sent = await sock.sendMessage(jid, { video: standardFile })
if (sent) {
    await sock.sendMessage(jid, { video: hevcFile, association: { type: 'HEVC_VIDEO_DUAL_UPLOAD', parent: sent } })
}
```

You can send HD and HEVC copies in chats, groups, and channels. For view-once media, video notes, GIFs, edits, status, and broadcasts, send the file without an `HD` or `HEVC_VIDEO_DUAL_UPLOAD` association; Baileys rejects those with a 400 error. If your HD file is no larger than the standard copy, send it as a normal message.

[Associated messages](https://baileys.wiki/advanced/encrypted-addons.md#associated-messages) explains how Baileys links two messages, and lists every type.

## Audio file

To play on every device, the audio should be Ogg Opus with one channel. Convert other files with `ffmpeg` first:

> [tab] Android
>
> ![An audio file with a play button and its length](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/audio/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=ac0408853f1cbd6f4f58e4c0dc21635f)

> [tab] Web
>
> ![An audio file with a play button and its length](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/audio/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=8435eb26201e37ebf034769b508f3ab8)

Audio file

```bash theme={null}
ffmpeg -i input.mp4 -c:a libopus -ac 1 -avoid_negative_ts make_zero output.ogg
```

`-c:a libopus` picks the codec, `-ac 1` makes it mono, and `-avoid_negative_ts make_zero` fixes the timestamps.

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        audio: {
            url: './Media/output.ogg'
        },
        mimetype: 'audio/ogg; codecs=opus'
    }
)
```

If you leave out `seconds`, Baileys reads the duration from the file's headers without decoding the audio. This works for Ogg (Opus, Vorbis, FLAC, Speex), MP4/M4A, MP3, AAC (ADTS), WAV, AMR and FLAC. For other formats, the audio is sent without a duration.

If you leave out `mimetype`, Baileys reads the type from the file too: MP3, MP4/M4A, AAC, AMR (narrowband), WAV and Ogg Opus are sent with their own type. Voice notes (`ptt: true`) and other formats, such as AMR-WB, are sent as `audio/ogg; codecs=opus`. Baileys only converts audio for voice notes, and only when you ask for it.

## Voice note

Set `ptt: true` to send the audio as a voice note. Add `convertAudio: true` to have Baileys turn it into the format of WhatsApp's own voice notes.

> [tab] Android
>
> ![A voice note with its waveform and the picture of the sender](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/voice-note/android-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=268e0e65c0985bd94d4d8506cdb54fd1)

> [tab] Web
>
> ![A voice note with its waveform and the picture of the sender](https://mintcdn.com/whiskeysockets/0bLZkP_LQW0bfawR/images/messages/voice-note/web-light.webp?fit=max\&auto=format\&n=0bLZkP_LQW0bfawR\&q=85\&s=9d3dfe5b6181be1502cf5bec1cd0630a)

Voice note

```typescript theme={null}
await sock.sendMessage(jid, {
    audio: { url: './hello.mp3' },
    ptt: true,
    convertAudio: true
})
```

WhatsApp records voice notes as mono Ogg Opus at 16 kHz. Its phone apps put several audio frames in each packet, usually three of 20 ms. WhatsApp Web and `ffmpeg` put one frame in each packet. iPhones were reported to refuse `ffmpeg` files with one frame in each packet, and files at 48 kHz.

With `convertAudio: true`, Baileys looks at the start of the file and does only what is needed:

* A file that already has this format is sent as it is.
* An Ogg Opus file that only has one frame in each packet is packed again, with 60 ms in each. This doesn't change the sound and doesn't need `ffmpeg`.
* Anything else is converted with `ffmpeg`, which has to be installed.

If the conversion fails or finds that the file is damaged, `sendMessage` throws and nothing is sent. A file that needs no conversion is only checked up to its first audio, so damage after that is not noticed. `ffmpeg` is stopped after 10 minutes.

Without `convertAudio`, the file is sent as it is. Baileys logs a warning if it isn't mono Ogg Opus, but not for the sample rate or the packets. To check those too, use `getVoiceNoteIssues`. It takes a path or a `Buffer`, reads the file up to the first audio, and returns an empty list when there is nothing to convert.

```typescript theme={null}
import { getVoiceNoteIssues } from 'baileys'

const issues = await getVoiceNoteIssues('./hello.mp3')
console.log(issues) // ['not-ogg-opus']
```

If the optional `audio-decode` package is installed, Baileys computes the waveform shown in the chat. You can also pass your own in `waveform`: a `Uint8Array` with 64 values from 0 to 100.

## Document

Send any file as a document. `mimetype` is required, and `fileName` is the name the recipient sees.

> [tab] Android
>
> ![A PDF with a preview of its first page, its name, size and a caption](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/document-caption/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=6f354ee91e44c68a489bca88d17fd79f)

> [tab] Web
>
> ![A PDF with a preview of its first page, its name, size and a caption](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/document-caption/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=3b2958a2bb227fbbf18036bbd54fa673)

Document

```typescript theme={null}
await sock.sendMessage(jid, {
    document: { url: './report.pdf' },
    mimetype: 'application/pdf',
    fileName: 'report.pdf',
    caption: 'Quarterly report'
})
```

With a caption, the document you receive is inside `documentWithCaptionMessage`. [Unwrap it](https://baileys.wiki/messaging/receiving-messages.md#find-the-content) to read it.

To show a preview of the first page, pass a picture of it in `previewImage`. It needs `sharp` or `jimp`. Baileys doesn't render documents, so create the picture yourself. `pageCount` adds the number of pages.

```typescript theme={null}
await sock.sendMessage(jid, {
    document: { url: './report.pdf' },
    mimetype: 'application/pdf',
    fileName: 'report.pdf',
    previewImage: { url: './report-page-1.png' },
    pageCount: 12
})
```

Baileys makes two previews from the picture, as WhatsApp Web does for a PDF:

* A small one inside the message, of at most 1300 bytes, which shows right away.
* A sharp one of up to 480 pixels, which is uploaded next to the document. Channels don't get this one.

The picture can have up to 16 MB. If the previews can't be made within 30 seconds, the document is sent without them. To set the small one yourself, pass a JPEG in `jpegThumbnail`: a `Buffer`, a `Uint8Array` or a base64 string.

`title` is the document's title. If you leave it out, Baileys uses `fileName`, like WhatsApp Web. Set `contactVcard: true` when the document is a contact card (`.vcf`).

## Sticker

Stickers are `.webp` files. Baileys stamps `stickerSentTs` on newly prepared sticker sends (forwarded stickers keep their original timestamp), and you can pass `emojis` (space-separated), `isAiSticker`, `isLottie` and `premium` when the sticker carries them. Baileys reads the WebP header and sets `isAnimated` for animated stickers, whether you pass a `Buffer`, a `url` or a `stream`. Pass `isAnimated` yourself to override the detection. For animated stickers, Baileys also computes `firstFrameSidecar` and `firstFrameLength` while encrypting, so a recipient can verify and show the first frame before the whole sticker downloads. Channel media is sent unencrypted and carries none.

> [tab] Android
>
> ![A sticker of a smiling mug, without a bubble around it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/sticker/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=c822f0b4ee944ee228c14d2051a650ff)

Sticker

> [tab] Android
>
> ![An animated sticker of a smiling mug that tilts](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/sticker-animated/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=0daa16b010cd284f3cdc55138e590beb)

Animated sticker

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        sticker: fs.readFileSync('Media/sticker.webp')
    }
)
```

### Sticker with sound

Pass `sound` to send a sticker that plays audio, at most 1 MB and 30 seconds. Ogg Opus and MP4/M4A are sent as they are; other audio, such as an MP3 file or Buffer, is converted to Ogg Opus with `ffmpeg`, which has to be installed. Channels, statuses and bots do not accept stickers with sound.

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        sticker: fs.readFileSync('Media/sticker.webp'),
        sound: { url: './Media/sound.ogg' }
    }
)
```

## Sticker pack

Pass `stickerPack` to send a whole pack. The recipient sees it as a pack they can open and save, the same as one sent from the WhatsApp app. Baileys zips the stickers with the cover, encrypts the archive and uploads it, then uploads a preview of the first four stickers.

> [tab] Web
>
> ![A sticker pack with its name, a preview of four stickers and a button to view it](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/sticker-pack/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=bcca30e140dd37eb400b18085ab704b0)

Sticker pack

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        stickerPack: {
            name: 'Cats',
            publisher: 'Baileys',
            description: 'Cats doing cat things',
            cover: { url: './Media/cover.png' },
            stickers: [
                { data: { url: './Media/cat-1.webp' }, emojis: ['😺'] },
                { data: { url: './Media/cat-2.webp' }, accessibilityLabel: 'A cat asleep on a keyboard' }
            ]
        }
    }
)
```

* `stickers` holds 1 to 60 stickers, with at most 180 emojis across the pack. Each sticker can be at most 1 MB.
* WebP stickers are sent unchanged, so animation and sticker metadata are kept. Other image formats are converted to 512x512 WebP, which needs `sharp`; without it, a pack with a non-WebP sticker is rejected. Baileys reads at most 16 MB of each image it converts.
* The `cover` becomes the pack's tray icon. It needs `sharp` or `jimp`, unless it is already a PNG.
* The preview needs `sharp`. Without it the pack is sent without one, and WhatsApp Web builds its own from the stickers.
* `packId` is optional. Use 1 to 128 letters, digits, `.`, `_` and `-`.
* Channels do not accept sticker packs.

Give a sticker an `audio` to play when it is tapped, and send the pack as `audioStickerPack` (the same shape as `stickerPack`; a `stickerPack` with audio is sent the same way); stickers without audio can be mixed in. The audio can be at most 256 KB and 10 seconds. Ogg Opus and MP4/M4A are sent as they are; other audio, such as an MP3 file or Buffer, is converted to Ogg Opus with `ffmpeg`, which has to be installed. Channels, statuses and bots do not accept packs with audio.

```typescript theme={null}
await sock.sendMessage(
    jid,
    {
        audioStickerPack: {
            name: 'Cats',
            publisher: 'Baileys',
            cover: { url: './Media/cover.png' },
            stickers: [
                { data: { url: './Media/cat-1.webp' }, emojis: ['😺'], audio: { url: './Media/meow.opus' } },
                { data: { url: './Media/cat-2.webp' } }
            ]
        }
    }
)
```

Baileys checks all of this before uploading anything and throws a `Boom` error with status 400 when a pack breaks a rule.

## Packages for previews

Baileys makes the small previews itself when one of these optional packages is installed:

| Media type | Dependency | Install command |
| - | - | - |
| Images | `jimp` or `sharp` | `yarn add jimp` or `yarn add sharp` |
| Sticker pack previews | `sharp` | `yarn add sharp` |
| Document previews | `sharp` or `jimp` | `yarn add sharp` or `yarn add jimp` |
| Videos | `ffmpeg` (system) | Install via your package manager |

Without them, messages are sent without a preview. Sticker packs are the exception: converting a sticker that is not WebP needs `sharp`.

## Upload timeout

Baileys tries each WhatsApp upload host in turn until one accepts the file. On Node.js, an upload that goes 60 seconds without network activity is abandoned and Baileys tries the next host. A large upload that is still moving is not cut off. If every host fails, `sendMessage` throws `Media upload failed on all hosts`.

Set `mediaUploadTimeoutMs` in the `sendMessage` options to change the limit, or `0` to turn it off. On runtimes other than Node.js, the value is the total time allowed for each upload, and there is no default.

```typescript theme={null}
await sock.sendMessage(
    jid,
    { video: { url: './Media/long-video.mp4' } },
    { mediaUploadTimeoutMs: 120_000 }
)
```

## Good to know

* **People can start before all of it has arrived.** While it encrypts, Baileys adds checksums for parts of the file: `streamingSidecar` for video and audio, `firstFrameSidecar` and `firstFrameLength` for animated stickers, and `scansSidecar` and `scanLengths` for progressive JPEG photos with at least three scans. The last two are left out when two scans end within the same 16-byte encryption block, as in WhatsApp Web. That happens with very small scans.
* **Channels.** WhatsApp stores channel media without encryption, so files in channels don't have these partial checksums. They still have the `fileSha256` of the whole file.

## Related

* [Download media](https://baileys.wiki/messaging/downloading-media.md)
* [Buttons and lists](https://baileys.wiki/messaging/interactive-messages.md#header-media): a photo, video or document above buttons
* [Image polls](https://baileys.wiki/messaging/polls-and-events.md#image-poll)


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.