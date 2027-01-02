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

# Buttons and lists

> Send reply buttons, links, offers, carousels and lists, and read what people tapped.

Buttons let people answer with a tap, open a link, call you or copy a code. Lists and carousels show several choices in one message. This page shows how to send each type and read the answer.

> [!WARNING]
>
> WhatsApp built these messages for business accounts, and each app has its own rules for them. The types here show on Android, iPhone, WhatsApp Web, Windows and Mac, with a few gaps. See [Where each type renders](#where-each-type-renders).

## Reply buttons

People tap one, and you get its `id`:

> [tab] Android
>
> ![A question with a footer and two reply buttons](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/reply-buttons/android-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=b1abd4e8c13c0f7b997eb7e0c80903d5)

> [tab] Web
>
> ![A question with a footer and two reply buttons](https://mintcdn.com/whiskeysockets/kNmarl-hi1Dgqtbp/images/messages/reply-buttons/web-light.webp?fit=max\&auto=format\&n=kNmarl-hi1Dgqtbp\&q=85\&s=1031763ab688857260d329d381b412f2)

Reply buttons

```typescript theme={null}
await sock.sendMessage(jid, {
	replyButtons: {
		header: { title: 'Confirm' },
		body: 'Continue with the order?',
		footer: 'Shop',
		buttons: [
			{ id: 'yes', text: 'Yes' },
			{ id: 'no', text: 'No' }
		]
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![A question with one reply button](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/reply-buttons-1/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=c25110c0eebe3feed1268618acdc96ee)
>
> > [tab] Web
> >
> > ![A question with one reply button](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/reply-buttons-1/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=14055d49fab3d43cfa139713dd981b71)
>
> One button
>
> > [tab] Android
> >
> > ![A question with three reply buttons](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/reply-buttons-3/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=78d5bcb23659a74e8ef689649c805721)
>
> > [tab] Web
> >
> > ![A question with three reply buttons](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/reply-buttons-3/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=896adf536cfdce2eed5dae8ce7bda019)
>
> Three buttons
>
> > [tab] Android
> >
> > ![A photo above a question with reply buttons](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/reply-buttons-image/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=f4323c73821c0efa3222abaa7cf95052)
>
> > [tab] Web
> >
> > ![A photo above a question with reply buttons](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/reply-buttons-image/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=9559b87fbd0e1e5a34d5358792f6f8df)
>
> With a picture

The header can also be an image, video, document or location. The answer has `type: 'template'`, see [Read the reply](#read-the-reply).

## Native flow buttons

`replyButtons` is a shortcut. `interactive` with `nativeFlow` is the full form, and the one WhatsApp uses for current business messages:

> [tab] Android
>
> ![A question with two reply buttons](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/quick-replies/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=e074c062ccecda59ee5858982c3ef366)

> [tab] Web
>
> ![A question with two reply buttons](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/quick-replies/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=17ded8d7c53ce188960fac27fb5c3de0)

Quick replies

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		header: { title: 'Sizes' },
		body: 'Pick a size',
		footer: 'Shop',
		nativeFlow: {
			buttons: [
				{ type: 'quick_reply', id: 'size_s', text: 'Small' },
				{ type: 'quick_reply', id: 'size_l', text: 'Large' }
			]
		}
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![A question with one quick reply](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/quick-replies-1/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=56e5ea57db0a5f9bfa65770807dab9a7)
>
> > [tab] Web
> >
> > ![A question with one quick reply](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/quick-replies-1/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=123dc5a161e1bff1f6e5f461ee3af4a3)
>
> One quick reply
>
> > [tab] Android
> >
> > ![A question with three quick replies](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/quick-replies-3/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=4350b143511682094847e91cc0d36a26)
>
> > [tab] Web
> >
> > ![A question with three quick replies](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/quick-replies-3/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=5c3b36766a0906d685b5216272ed9b4a)
>
> Three quick replies
>
> > [tab] Android
> >
> > ![A question with ten quick replies](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/quick-replies-10/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=baa2a676594ba98314ae9c6ebab7ad5e)
>
> > [tab] Web
> >
> > ![A question with ten quick replies](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/quick-replies-10/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=6cf36ce28ddbb4b313166ba56493e097)
>
> Ten quick replies
>
> > [tab] Android
> >
> > ![A title above the text and the buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/buttons-title/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=6e18cfbaf8703111d0f14007b6fa699d)
>
> > [tab] Web
> >
> > ![A title above the text and the buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/buttons-title/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=697d357b25f44f068ec60f7a6086efad)
>
> Title
>
> > [tab] Android
> >
> > ![A footer in small print between the text and the buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/buttons-footer/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=ba4aec3423f238b4b8a8b435d1601135)
>
> > [tab] Web
> >
> > ![A footer in small print between the text and the buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/buttons-footer/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=2c068411c94650d0109d1ffa830093e5)
>
> Footer
>
> > [tab] Android
> >
> > ![A title above the text and a footer below it](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/buttons-title-footer/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=004e60ecd5e430b02bfc8cc9eda316e1)
>
> > [tab] Web
> >
> > ![A title above the text and a footer below it](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/buttons-title-footer/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=0765d1960e3bdb8c8c2c3c123ecb4a96)
>
> Title and footer

Other buttons open a link or start a call. They don't send you a reply:

> [tab] Android
>
> ![A message with a button that opens a link](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/cta-url/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=74b28c72ec655d64d51b96eb5c9c689c)

> [tab] Web
>
> ![A message with a button that opens a link](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/cta-url/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=9407f5047bc708bf20188ee070e4b396)

Link button

> [tab] Android
>
> ![A message with a button that starts a call](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/cta-call/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=75e30d5ff07d7d05c3ab424e5a5be8b6)

> [tab] Web
>
> ![A message with a button that starts a call](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/cta-call/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=2c785f3479e137c11dfc992961327018)

Call button

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		body: 'Your order has shipped',
		nativeFlow: {
			buttons: [
				{ type: 'cta_url', text: 'Track', url: 'https://example.com/track/123' },
				{ type: 'cta_call', text: 'Call us', phoneNumber: '+15550100' }
			]
		}
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![A message with two link buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/cta-two-links/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=66c437be56547c9f58c8ce5ebb7da82e)
>
> > [tab] Web
> >
> > ![A message with two link buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/cta-two-links/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=e2ec3e6a835d15565a43a541068a0fa6)
>
> Two links
>
> > [tab] Android
> >
> > ![A message with three link buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/cta-three-links/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=49f237663d15d764f9879d6cf9f546e9)
>
> > [tab] Web
> >
> > ![A message with three link buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/cta-three-links/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=02d8e3f1f1b327434adefc7170f7ec95)
>
> Three links
>
> > [tab] Android
> >
> > ![A message with a link button, a call button and a copy button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/cta-link-call-copy/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=ed72b4b10474ebf0d0359c3424492c04)
>
> > [tab] Web
> >
> > ![A message with a link button, a call button and a copy button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/cta-link-call-copy/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=7b3ec5ff5d3cf258d6c832e55d492991)
>
> Link, call and copy
>
> > [tab] Android
> >
> > ![A message with a quick reply and a link button](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/mixed-buttons/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=f5be19049c2206bba620b3c03c8cd1f5)
>
> Quick reply and link

Use only quick replies, up to 10, or only link, call and copy buttons, up to 3. WhatsApp Web refuses a message that mixes them or has more, and Baileys logs a warning. Phones and WhatsApp for Mac still show it.

### Open a page inside WhatsApp

Set `webview: true` on a link button to open the page inside WhatsApp instead of the browser. People can close it and are back in the chat:

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		body: 'Your table for two is ready to book',
		nativeFlow: {
			buttons: [{ type: 'cta_url', text: 'Book a table', url: 'https://example.com/book', webview: true }]
		}
	}
})
```

WhatsApp decides whether to follow this, so make sure that the page also works in a normal browser. WhatsApp Web always opens it in the browser.

### Copy-code buttons

`cta_copy` copies a code with one tap:

> [tab] Android
>
> ![A card with the name of the shop and a discount code](https://mintcdn.com/whiskeysockets/AKV6LfIEc88rfaPa/images/messages/copy-code-auto/android-light.webp?fit=max\&auto=format\&n=AKV6LfIEc88rfaPa\&q=85\&s=f58d177e8358e5c3618671bdd9c04a3e)

> [tab] Web
>
> ![A discount code with a button that copies it](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/copy-code-auto/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=a1b11e35158663d01c2de721b5e416eb)

Copy-code button

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		header: { title: 'Discount' },
		body: 'Your code: SAVE10',
		footer: 'Shop',
		nativeFlow: {
			buttons: [{ type: 'cta_copy', text: 'Copy code', code: 'SAVE10' }]
		}
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![A photo above a discount code that people can copy](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/copy-code-auto-image/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=a8cd99cb94b3ad0aeebeceb7af2770c3)
>
> > [tab] Web
> >
> > ![A photo above a discount code that people can copy](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/copy-code-auto-image/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=f9c77dd92b81f0f62e5263a95f580056)
>
> With a picture
>
> > [tab] Android
> >
> > ![A card with a discount code](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/copy-code-offer/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=8c45c424ac2b067edaa7f945d48a7d43)
>
> Format 'offer'
>
> > [tab] Web
> >
> > ![A message sent in the interactive format](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/copy-code-interactive/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=5b831fc9d68f5b06f9eec8f75c44c392)
>
> Format 'interactive'

Put the code in the text too, as here, so that people can read and copy it on any app. To give the code a title and an end date, send an [offer](#offer-buttons).

Phones and WhatsApp Web need different forms of this button. In individual chats Baileys sends each device the one it can show. In groups everyone gets the same message. To choose the form yourself, see [Copy-code formats](https://baileys.wiki/advanced/interactive-internals.md#copy-code-formats).

### Offer buttons

On a phone, an offer is a card with its name, a code or a link, and an end date if you set one. A tap on the card copies the code or opens the link. Set it with `limitedTimeOffer`, next to `buttons`. You can combine it with link buttons, like "Shop now" here:

> [tab] Android
>
> ![An offer card with its name, end date and code, above a link button](https://mintcdn.com/whiskeysockets/AKV6LfIEc88rfaPa/images/messages/limited-time-offer/android-light.webp?fit=max\&auto=format\&n=AKV6LfIEc88rfaPa\&q=85\&s=5522e7d458c65b0b2de1616e43b1e9e1)

> [tab] Web
>
> ![An offer with a link button and a button that copies the code](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/limited-time-offer/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=aa290e58861097d24ae99952a0690b47)

Offer button

> [tab] Android
>
> ![An offer that shows a link instead of a code](https://mintcdn.com/whiskeysockets/AKV6LfIEc88rfaPa/images/messages/limited-time-offer-link/android-light.webp?fit=max\&auto=format\&n=AKV6LfIEc88rfaPa\&q=85\&s=7018551d9ae0d34d4614afe1cc024a43)

Offer with a link

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		body: 'Use code SAVE20 before midnight',
		nativeFlow: {
			buttons: [{ type: 'cta_url', text: 'Shop now', url: 'https://example.com' }],
			limitedTimeOffer: {
				text: '20% off today',
				copyCode: 'SAVE20',
				expirationTime: new Date('2027-01-15T23:59:59Z')
			}
		}
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![An offer with a code and no other button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/lto-code-only/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=0ae0db3498a99c4d0f0a2738329501d5)
>
> > [tab] Web
> >
> > ![An offer with a code and no other button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/lto-code-only/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=2cc6830bb741c457772748262f1f4d7a)
>
> Only a code
>
> > [tab] Android
> >
> > ![An offer with a link and no other button](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/lto-link-only/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=33449423c9dc01051d84346b2c4b8065)
>
> > [tab] Web
> >
> > ![An offer with a link and no other button](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/lto-link-only/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=f7442f45c891be12b00899543b65ba84)
>
> Only a link
>
> > [tab] Android
> >
> > ![An offer that ends tomorrow](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/lto-exp-tomorrow/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=f4a1052d989e7393a76f41497124f08c)
>
> > [tab] Web
> >
> > ![An offer that ends tomorrow](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/lto-exp-tomorrow/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=f62f68b8a21bdafe9f7ea516f2862bfe)
>
> Ends tomorrow
>
> > [tab] Android
> >
> > ![An offer whose end date has passed](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/lto-exp-past/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=680bfd16604825aedc1b629012db17ee)
>
> > [tab] Web
> >
> > ![An offer whose end date has passed](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/lto-exp-past/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=7f17418951fb77107a33f4d32f93f387)
>
> Offer ended
>
> > [tab] Android
> >
> > ![An offer with quick replies below it](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/lto-quick-replies/android-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=6f9888b2b84fa831a9b17672f0291976)
>
> > [tab] Web
> >
> > ![An offer with quick replies below it](https://mintcdn.com/whiskeysockets/F6OvimwuXyM-GILA/images/messages/lto-quick-replies/web-light.webp?fit=max\&auto=format\&n=F6OvimwuXyM-GILA\&q=85\&s=c05e1646b5b92291a8815575b90fde99)
>
> With quick replies

* `text` is the name of the offer.
* `copyCode` is the code to copy. You can pass `url` instead, to open a page. If you set both, `copyCode` wins.
* `expirationTime` is optional and takes a `Date` or Unix milliseconds.

WhatsApp Web doesn't show offers. In individual chats, Baileys sends it a normal button instead: a copy button for a code, or a link button for a link. If the message has quick replies or already has three buttons, Baileys puts the code or the link in the text.

### Catalog buttons

`cta_catalog` opens the catalog of a business account. Add `productId` to open one product.

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		body: 'See what is new in our shop',
		nativeFlow: {
			buttons: [{ type: 'cta_catalog', text: 'Open the catalog', businessPhoneNumber: '15550100' }]
		}
	}
})
```

`catalog_message` does the same without a label of your own: WhatsApp picks the text. With `thumbnailProductRetailerId` you choose the product whose picture it shows.

`businessPhoneNumber` takes a phone number with its country code. A LID gives a broken link, so Baileys refuses it. To set up a catalog, see [Business accounts](https://baileys.wiki/features/business.md).

### WhatsApp Flows buttons

A Flow is a form that Meta hosts for a business. If you have one, `galaxy_message` opens it:

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		body: 'Book your visit',
		nativeFlow: {
			buttons: [{ type: 'galaxy_message', text: 'Pick a time', flowId: '1234567890', flowToken: 'visit-42' }]
		}
	}
})
```

`flowToken` comes back with the answer, so you know which message it belongs to. Baileys makes one if you leave it out. A Flow of another business shows the button, but fails when someone taps it.

Without a Meta business account, use a [form](https://baileys.wiki/messaging/forms.md) instead.

### Header media

The header can carry one image, video or document. Baileys uploads it like any other media.

> [tab] Android
>
> ![A photo above the text and a link button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/header-image/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=6b6782adb76a8fcf65bb9354272d9eb5)

> [tab] Web
>
> ![A photo above the text and a link button](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/header-image/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=64e79e90e9566cb31eeb65c62bb6f401)

Picture above the buttons

> [tab] Web
>
> ![A video above the text and a link button](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/header-video/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=41938aa7c0608f1a1ddbae210499d35c)

Video above the buttons

> [tab] Android
>
> ![A PDF above the text and a link button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/header-document/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=a6d8935b60865a1c8dd03dc94636efe4)

> [tab] Web
>
> ![A PDF above the text and a link button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/header-document/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=3041c2a7b4212581b0c27237bbcdbd62)

Document above the buttons

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		header: { image: { url: './product.jpg' } },
		body: 'New arrival',
		nativeFlow: {
			buttons: [{ type: 'cta_url', text: 'Buy', url: 'https://example.com/p/1' }]
		}
	}
})
```

For a document header, pass `mimetype` and optionally `fileName` next to `document`. Location headers are ignored by WhatsApp Web (the buttons still render without a map).

## Carousels

A carousel is a horizontal row of cards. Each card needs an image or video header and its own buttons (including `quick_reply`, `cta_url` or `cta_copy`).

> [tab] Android
>
> ![A row of cards, each with a photo and a button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/carousel/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=2ee7fc981865a17de5fcb0b6f6a52d22)

> [tab] Web
>
> ![A row of cards, each with a photo and a button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/carousel/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=b74a928f0d3616d39344391620366ad7)

Carousel

```typescript theme={null}
await sock.sendMessage(jid, {
	interactive: {
		body: 'Our picks this week',
		carousel: {
			cards: [
				{
					header: { image: { url: './a.jpg' } },
					body: 'Blue mug',
					buttons: [{ type: 'quick_reply', id: 'mug_blue', text: 'I want this' }]
				},
				{
					header: { image: { url: './b.jpg' } },
					body: 'Red mug',
					buttons: [{ type: 'cta_url', text: 'Details', url: 'https://example.com/red' }]
				}
			]
		}
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![Cards with a photo and a link button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-link/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=4f7fd80d485a7addf2f923ebf7f067c4)
>
> > [tab] Web
> >
> > ![Cards with a photo and a link button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-link/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=e373b8867a3b870feea0515ec55882b4)
>
> Links
>
> > [tab] Android
> >
> > ![Cards with a photo and a quick reply](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-quick-reply/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=21aaf1b3f43183beee47a5372c186fa4)
>
> > [tab] Web
> >
> > ![Cards with a photo and a quick reply](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-quick-reply/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=47d31075ea686a66727f5545deb654cc)
>
> Quick replies
>
> > [tab] Android
> >
> > ![Cards with a photo and a button that copies a code](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-copy/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=9e586923bbc0da673a76cfdbdf87da44)
>
> > [tab] Web
> >
> > ![Cards with a photo and a button that copies a code](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-copy/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=4121b776e6b57c276188750d74a3c85f)
>
> Copy a code
>
> > [tab] Android
> >
> > ![Cards with a photo and a call button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-call/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=78fa78344de094f82ffbf6430c5a7bf6)
>
> > [tab] Web
> >
> > ![Cards with a photo and a call button](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-call/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=67c0e2daea212291cba9ea5fddaf7861)
>
> Call
>
> > [tab] Android
> >
> > ![Cards with a photo and two buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-two-buttons/android-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=2c454cc7039120103f84ac4d6db915ee)
>
> > [tab] Web
> >
> > ![Cards with a photo and two buttons](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/carousel-two-buttons/web-light.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=6989d79d6bc416bb8cb74cd499917371)
>
> Two buttons per card

Carousels render on Android, iPhone and WhatsApp Web, including `cta_copy` buttons inside cards. WhatsApp for Mac shows a placeholder ("This message can't be displayed here") because its carousel feature flag is off.

## Lists

A list holds more choices than buttons can. People open it with the button and pick one row:

> [tab] Android
>
> ![A question with a button that opens the list](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/list/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=663997f82117b2db082d4c08118efe7c)

> [tab] Web
>
> ![A question with a button that opens the list](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/list/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=6a47db1aacd9a53e4ea37f4333de69ff)

List

> [tab] Android
>
> ![The open list with three rows to pick from](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/list/android-light-open.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=8a1532271ebc6917f79a753b3a780196)

> [tab] Web
>
> ![The open list with three rows to pick from](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/list/web-light-open.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=bc6c49a1a8352c9cf3be1492aa8d326b)

Open list

```typescript theme={null}
await sock.sendMessage(jid, {
	list: {
		title: 'Menu',
		body: 'Choose a drink',
		footer: 'Cafe',
		buttonText: 'Open menu',
		sections: [
			{
				title: 'Hot',
				rows: [
					{ id: 'tea', title: 'Tea', description: 'Black tea' },
					{ id: 'coffee', title: 'Coffee' }
				]
			}
		]
	}
})
```

> [accordion] Variations
>
> > [tab] Android
> >
> > ![The open list with its rows in several sections](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/list-multi-section/android-light-open.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=ca85e59fa95df7b00fb36133901859ac)
>
> > [tab] Web
> >
> > ![The open list with its rows in several sections](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/list-multi-section/web-light-open.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=e497fae61c6522f3e8603086bfc482b0)
>
> Several sections
>
> > [tab] Android
> >
> > ![The open list with a description below each row](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/list-descriptions/android-light-open.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=1e65ceb7c71289d25e60b3562a0e3039)
>
> > [tab] Web
> >
> > ![The open list with a description below each row](https://mintcdn.com/whiskeysockets/TonA5tg46vQqBBJD/images/messages/list-descriptions/web-light-open.webp?fit=max\&auto=format\&n=TonA5tg46vQqBBJD\&q=85\&s=baedaccb3aa4a4c3fcf282851d352cb6)
>
> Rows with descriptions

Use `list` for menus, not a `single_select` button. Lists show in every app.

## Forms

A form asks up to three steps of questions in the chat, with choices, pills and text fields. People send all answers back as one message. See [Forms](https://baileys.wiki/messaging/forms.md) for every kind of step, how to read the answers, and a full example.

> [tab] Android
>
> ![A question with a Give feedback button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/form/android-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=15915b6144b6d694203ffc7274509dfc)

> [tab] Web
>
> ![A question with a Give feedback button](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/form/web-light.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=062c743358af41a3aace47dc10b0ae8c)

Form

> [tab] Android
>
> ![The first of three steps, a question with three answers to pick from](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/form/android-light-open.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=d903ffe27b1918d26e80888bce75000a)

> [tab] Web
>
> ![The first of three steps, a question with three answers to pick from](https://mintcdn.com/whiskeysockets/xKMuPuWgXC75zOYr/images/messages/form/web-light-open.webp?fit=max\&auto=format\&n=xKMuPuWgXC75zOYr\&q=85\&s=83c0b176be6a8c6cca1153cc87a8ffbb)

Open form

## Read the reply

Replies arrive in `messages.upsert` like any other message. `getInteractiveResponse` turns every reply type into one shape.

> [tab] Android
>
> ![A question with two reply buttons, and the answer that quotes it](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/quick-reply-response/android-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=afd1ca4ed8d907975851875d6031e778)

> [tab] Web
>
> ![A question with two reply buttons, and the answer that quotes it](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/quick-reply-response/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=90fadadaedcb5fd8ba1e7d0028af437c)

Answer to quick replies

> [tab] Web
>
> ![A question with a list button, and the picked row that quotes it](https://mintcdn.com/whiskeysockets/f9za6fL3KOthUYR5/images/messages/list-response/web-light.webp?fit=max\&auto=format\&n=f9za6fL3KOthUYR5\&q=85\&s=834fe3acdd9e96431b518418178f0c34)

Answer to a list

```typescript theme={null}
import { getInteractiveResponse } from 'baileys'

sock.ev.on('messages.upsert', ({ messages }) => {
	for (const msg of messages) {
		const response = getInteractiveResponse(msg)
		if (!response) continue

		// the message that was answered
		console.log(response.quotedId)

		switch (response.type) {
			case 'template': // quick reply on interactive messages, carousels and templates
				console.log(response.id, response.text, response.carouselCardIndex)
				break
			case 'buttons': // reply button on a buttonsMessage
			case 'list': // list row
				console.log(response.id)
				break
			case 'native_flow': // interactiveResponseMessage
				console.log(response.name, response.params)
				break
		}
	}
})
```

| What the user tapped | Reply message | `type` |
| - | - | - |
| Native flow, carousel or template quick reply | `templateButtonReplyMessage` | `template` |
| Reply button on a `buttonsMessage` from another client | `buttonsResponseMessage` | `buttons` |
| List row | `listResponseMessage` | `list` |
| Flow, form or `single_select` on the phone | `interactiveResponseMessage` | `native_flow` |

For `native_flow` replies, `params` holds the parsed `paramsJson` and `id` holds `params.id` when it is a string. Replies to a [form](https://baileys.wiki/messaging/forms.md) also have `answers`.

The reply to a [WhatsApp Flow](#whatsapp-flows-buttons) has `flowResponse`. Its `answers` holds the values by field name, and `fields` lists every field with its screen and label:

```typescript theme={null}
const response = getInteractiveResponse(msg)
if (response?.type === 'native_flow' && response.flowResponse) {
	console.log(response.flowResponse.answers) // { day: 'tomorrow', ... }
}
```

## Send a reply

You can answer interactive messages from Baileys too.

```typescript theme={null}
import { proto } from 'baileys'

// quick reply on an interactive message or template
await sock.sendMessage(jid, {
	buttonReply: { id: 'size_l', displayText: 'Large', index: 1 },
	type: 'template'
}, { quoted: msg })

// reply button
await sock.sendMessage(jid, {
	buttonReply: { id: 'yes', displayText: 'Yes', index: 0 },
	type: 'plain'
})

// list row
await sock.sendMessage(jid, {
	listReply: {
		title: 'Tea',
		listType: proto.Message.ListResponseMessage.ListType.SINGLE_SELECT,
		singleSelectReply: { selectedRowId: 'tea' }
	}
})

// native flow
await sock.sendMessage(jid, {
	nativeFlowResponse: { name: 'galaxy_message', params: { flow_token: 'abc' }, body: 'Sent' }
})
```

## Where each type renders

WhatsApp Desktop for Windows runs WhatsApp Web and shares its behavior. WhatsApp for Mac shares the iOS codebase, with its own companion feature flags (such as carousels disabled).

| Type | WhatsApp Web / Windows | Consumer Android | Business Android | iPhone | WhatsApp for Mac |
| - | - | - | - | - | - |
| Quick replies (`quick_reply`, `replyButtons`) | Renders | Renders | Renders | Renders | Renders |
| `cta_url` | Renders | Renders | Renders | Renders | Renders |
| `cta_call` | Renders (a click opens a dialog instead of calling) | Renders | Renders | Renders | Renders |
| `cta_copy` (default `'auto'`, text-only, 1:1) | Renders and copies | Renders and copies (offer button) | Renders and copies (offer button) | Renders and copies (offer button) | Hidden (use a `cta_copy` button with `copyButtonFormat: 'offer'` for Mac) |
| `cta_copy` (default `'auto'`, with header media, 1:1) | Renders and copies | Renders and copies | Renders and copies | Renders and copies | Hidden (use a `cta_copy` button with `copyButtonFormat: 'wrapped'` for Mac) |
| `cta_copy` (`copyButtonFormat: 'offer'`, text-only) | Does not render card | Renders and copies | Renders and copies | Renders and copies | Renders and copies |
| `cta_copy` (`copyButtonFormat: 'wrapped'`) | Does not render | Renders and copies with header media; hidden if text-only | Renders and copies | Renders and copies | Renders and copies |
| Carousel (image or video cards, including `cta_copy`) | Renders | Renders | Renders | Renders | Placeholder ("can't be displayed here") |
| List (`list`) | Renders | Renders | Renders | Renders | Renders |
| Mixed quick replies and CTA buttons | Does not render | Renders | Renders | Renders | Renders |
| `cta_catalog`, `catalog_message`, order, payment, booking, signup, form and `galaxy_message` flows | Renders when parameters match and flow is enabled | Depends on flow parameters and flags | Depends on flow parameters and flags | Depends on flow parameters and flags | Depends on flow parameters and flags |
| `template` | Does not render | Does not render | Does not render | Does not render | Does not render |
| `single_select` | Asks to open the phone | Renders | Not verified | Hidden | Not verified |
| `send_location` | Asks to open the phone | Hidden | Not verified | Hidden | Not verified |
| Raw `buttonsMessage` | Rejected (400) | Rejected (400) | Rejected (400) | Rejected (400) | Rejected (400) |
| Replies (all types) | Renders | Renders | Renders | Renders | Renders |

## Types that don't show everywhere

Baileys still sends these, but some or all apps don't show them when they come from a linked device:

* **`template` (`templateMessage`)**: WhatsApp only shows templates that its server marks with an `<hsm>` node, which it adds for official WhatsApp Business API senders. Prefer `interactive` or `replyButtons`.
* **`single_select` and `send_location` buttons**: WhatsApp Web asks the user to open the phone, and iPhone hides them. Prefer `list` for menus, and ask for a location in a text message.

Raw `buttonsMessage` content is rejected with a 400 error, as in 7.2.4, and the deprecated `buildButtonsMessage` and `buildReplyButtons` helpers always throw. Use `replyButtons` or `interactive` instead.

Receiving and parsing replies to all of these types remains supported in `getInteractiveResponse`.

## Related

* [Forms](https://baileys.wiki/messaging/forms.md) and [payment buttons](https://baileys.wiki/messaging/payment-buttons.md)
* [Interactive message internals](https://baileys.wiki/advanced/interactive-internals.md): other native flows, their names, and what goes over the wire


This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.