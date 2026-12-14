# bindHold

Run an action once a press has been held, or keep repeating it until the press ends.

`bindHold` waits for a press to last before it acts: a button you hold to delete a project, a microphone you hold to record, a long press that opens a menu on a touch screen. `bindRepeat` builds on it for buttons that act right away and keep going while they're held, like the plus and minus beside a quantity.

Press and hold a button until it fills. Let go early and nothing changes. From the keyboard, focus a button and hold Space or Enter. Escape cancels the press.

## What It Does

A press needs nothing in your state. You give `bindHold` an element, it tells you when a press on it has been held, and your state keeps only what the action changes.

- **Every way to press.** A mouse, a finger, a pen, and Space or Enter while the element has focus all press it.
- **A click stays a click.** A short press that's released clicks as usual. A press that was held or canceled doesn't.
- **Canceling.** Moving away before the press is held, starting to scroll, pressing Escape, or moving focus away ends the press and runs nothing.
- **Progress for your styles.** The element has `data-holding` while it's pressed and `data-held` once it's held. `--hold-delay` carries the delay, so a button can fill over exactly that time.
- **Repeating.** `repeat` runs the action again at a steady pace for as long as the press lasts. `bindRepeat` also steps once for every press, so a quick tap counts too.
- **Touch screens.** The browser's own long-press menu stays closed while a finger or a pen presses.

## Use It

Import `bindHold` from `@ui-sdk/core`. It works on any element, inside a primitive or on its own.

### Bind an Element

Give `bindHold` the element, how long a press must last, and what to run. Keep the cleanup it returns:

```ts
import { bindHold } from "@ui-sdk/core"

const unbind = bindHold(button, {
  delay: 1500,
  onHold: () => deleteProject(),
})
```

`onHold` runs once a press lasts past `delay`, which is 500 milliseconds unless you set it.

In a [primitive](/docs/core/kernel/define-a-primitive#working-with-the-element), call it from the slot's `bind` and return the cleanup:

```ts
remove: slot({
  attrs: () => ({ type: "button" }),
  bind: (el, { api }) =>
    bindHold(el, {
      delay: 1500,
      onHold: () => api.remove(),
    }),
}),
```

The danger zone at the top binds each of its buttons this way, with a longer `delay` for the action that's hardest to take back.

### Show the Progress

While it's pressed, the element has `data-holding`, and `data-held` once it's held. `--hold-delay` holds the delay, so CSS can fill the button over exactly that time:

```css
[data-holding] .fill {
  transform: scaleX(1);
  transition: transform var(--hold-delay) linear;
}
```

Press and hold Delete Project until it fills. Let go early and nothing is deleted. From the keyboard, focus it and hold Space.

Say that the button needs holding in its label or its description, as the hint does here.

### Respond When a Press Ends

`onEnd` runs once when the press ends, with `held` and `canceled`. Together they tell you what happened:

```ts
onEnd: ({ held, canceled }) => {
  if (!held && !canceled) {
    log("Released before it filled")
  }
},
```

| `held`  | `canceled` | What Happened                                  |
| ------- | ---------- | ---------------------------------------------- |
| `false` | `false`    | Released before `delay`. The element clicks.   |
| `true`  | `false`    | Held, then released.                           |
| `false` | `true`     | Canceled before it was held.                   |
| `true`  | `true`     | Canceled after `onHold` ran, like with Escape. |

A short press still sends a click, so one button can answer both. The danger zone at the top uses that click to ask for a longer press. A click with no press behind it, like a screen reader's, gets the same answer.

## Cancel a Press

A press is canceled, and doesn't click, when one of these happens:

- The pointer moves more than `tolerance` pixels before the press is held. That's 10 unless you set it.
- A finger starts to scroll the page.
- Escape is pressed. The key goes no further, so a dialog or popup around the element stays open.
- Focus leaves the element or the window.

Raise `tolerance` when the target is small or people press it on the move:

```ts
bindHold(button, {
  tolerance: 24,
  onHold: () => startRecording(),
})
```

Once the press is held, the pointer can move as far as it likes.

## Repeat While Held

`bindRepeat` steps once when a button is pressed, then keeps stepping while it's held, like a stepper's buttons, a scroll arrow, or a remote's volume button. Give it what one step does:

```ts
import { bindRepeat } from "@ui-sdk/core"

const unbind = bindRepeat(button, {
  repeat: 80,
  onStep: () => zoomBy(5),
})
```

After `delay`, 400 milliseconds by default, `onStep` runs again every `repeat` milliseconds, 60 by default, until the press ends.

Press Zoom In once to add 5%. Hold it and the zoom keeps climbing until you let go or it reaches 400%. Slide off the button while holding and it waits until you come back.

You don't need a click handler. A mouse or a key steps as it goes down, and the click that follows doesn't step again. A finger or a pen steps when it lifts, or once it's held, so a scroll that starts on the button never steps. A click with no press behind it, like a screen reader's, steps once.

`bindRepeat` is built on `bindHold`, so the button has `data-holding` while it's pressed and `data-held` once it repeats. Releasing, a cancel from the browser, Escape, or focus leaving the button or the window ends the press.

## Stop at a Limit

Return `false` from `onStep` to stop repeating, like at the end of a range. `count` says which step of the press it is, starting at 1, and `onEnd` gets the total once the press ends:

```ts
bindRepeat(button, {
  disabled: () => zoom >= 400,
  onStep: () => {
    zoom = Math.min(zoom + 5, 400)
    return zoom < 400
  },
  onEnd: ({ count }) => log(`Zoomed in ${count} times`),
})
```

`disabled` turns down a press that starts at the limit, where a step would have nothing to do. `onEnd` also runs after the single step of a click.

## Slide Off the Button

While a press is held, the repeats wait whenever the pointer is off the button, and go on when it comes back, like a scroll bar's arrows. A tap that lifts off the button doesn't step.

Both come with `bindRepeat`. Try them on the zoom buttons above.

## Choose the Keys

Space and Enter press the element while it has focus. A short press of either clicks it with `bindHold` and steps once with `bindRepeat`. Held, they act at the same pace as a pointer, however fast the keyboard repeats the key.

`keys` changes the list. Pass an empty one to leave keys to the browser:

```ts
bindRepeat(button, {
  keys: [],
  onStep: () => zoomBy(5),
})
```

With no keys, `bindHold` listens to pointers only. `bindRepeat` still steps once for each click the browser sends.

## Wait Before the First Run

`bindHold` takes `repeat` too, for an action that waits until the press is held before its first run:

```ts
bindHold(button, {
  delay: 300,
  repeat: 1000,
  onHold: ({ count }) => showSeconds(count - 1),
})
```

`onHold` runs once the press is held, then every `repeat` milliseconds. Its `count` starts at 1. Return `false` to stop repeating. The press itself goes on until it's released or canceled.

## Choose Which Presses Count

`onPress` runs as a press starts, with `input` set to `mouse`, `touch`, `pen`, or `keyboard`. Return `false` to ignore the press. A context menu area can open on a long press for touch only, since a mouse has right-click:

```ts
bindHold(area, {
  keys: [],
  onPress: ({ input }) => input === "touch",
  onHold: ({ event }) => openMenuAt(event as PointerEvent),
})
```

`onPress` and `onHold` also receive `event`, the `pointerdown` or `keydown` that started the press. `onEnd` receives the event that ended it.

Pass `disabled` to refuse every press for a while. It's a function, asked as each press starts and again before each run while the press is held, so it also stops a hold from repeating:

```ts
disabled: () => saving,
```

Some presses are left alone before either is asked: another mouse button, a second finger, a key held with Alt, Control, or Command, and an event that an earlier handler prevented.

## On Touch Screens

While a finger or a pen presses, the browser's own long-press menu and the callout some phones show over a pressed element stay closed, so your action is the only thing a long press does. A press that turns into a scroll is canceled.

## Clean Up

`bindHold` and `bindRepeat` each return a function that removes their listeners. It also stops a press under way, and that press ends without calling `onEnd`.

## Examples

### Cart Quantities

A cart where each line has a stepper. Both buttons use `bindRepeat` with `repeat: 80`. `onStep` returns `false` at 1 and at the item's limit, `disabled` turns down a press that starts there, and `onEnd` reads out the final quantity once instead of every step on the way.

Click a plus or minus to change a quantity by one. Hold it and the quantity keeps going until you let go or it reaches the limit. From the keyboard, focus a button and hold Space or Enter.

### Voice Message

A composer whose microphone records for as long as it's held. `delay: 300` separates a hold from a click, then `repeat: 1000` runs `onHold` once a second and its `count` becomes the timer. `tolerance: 24` lets a finger drift a little before the recording starts, and `onHold` returns `false` at 15 seconds. `onEnd` sends the message when the press was released and discards it when `canceled` is set.

Press and hold the microphone, then let go to send what you recorded. Press Escape while holding to discard it. From the keyboard, focus the microphone and hold Space.

## Keyboard

| Key                       | What It Does                                                                              |
| ------------------------- | ----------------------------------------------------------------------------------------- |
| Space or Enter, held      | Presses the element. `bindHold` runs `onHold` after `delay`. `bindRepeat` keeps stepping. |
| Space or Enter, short     | Clicks the element with `bindHold`. Steps once with `bindRepeat`.                         |
| Escape, while pressing    | Cancels the press. A dialog or popup around the element stays open.                       |
| Tab, or any move of focus | Cancels the press.                                                                        |

The keys work while the element has focus. `keys` sets which ones press it.

## API Reference

### bindHold Options

- `delay?` (`number`): How long a press lasts before it's held, in milliseconds. Example: [Bind an Element](#bind-an-element).
- `repeat?` (`number`): Runs `onHold` again this often while held, in milliseconds, like a stepper's button. Without it, `onHold` runs once. Example: [Wait Before the First Run](#wait-before-the-first-run).
- `tolerance?` (`number`): How far a pointer can move before it's held, in pixels, before the press is canceled, like when a finger starts to scroll. Example: [Cancel a Press](#cancel-a-press).
- `keys?` (`string[]`): The keys that press it while it has focus. A short press clicks it, as a pointer's does. An empty list leaves keys alone. Example: [Choose the Keys](#choose-the-keys).
- `disabled?` (`(() => boolean)`): Whether a press can't start, and a held one stops repeating. Example: [Choose Which Presses Count](#choose-which-presses-count).
- `onPress?` (`((details: HoldDetails) => boolean | void)`): Runs as a press starts. Return `false` to ignore it, like a mouse press where only touch holds. Example: [Choose Which Presses Count](#choose-which-presses-count).
- `onHold?` (`((details: HoldDetails & { count: number; }) => boolean | void)`): Runs once the press is held, then every `repeat` milliseconds. Return `false` to stop repeating, like at a bound; the press goes on until it ends. Example: [Bind an Element](#bind-an-element).
- `onEnd?` (`((details: HoldEndDetails) => void)`): Runs once when the press ends, released or canceled. Example: [Respond When a Press Ends](#respond-when-a-press-ends).

### bindRepeat Options

- `delay?` (`number`): How long a press lasts before it starts repeating, in milliseconds. Example: [Repeat While Held](#repeat-while-held).
- `repeat?` (`number`): How often it steps again while held, in milliseconds. Example: [Repeat While Held](#repeat-while-held).
- `keys?` (`string[]`): The keys that press it while it has focus. An empty list leaves keys to the browser, which clicks a button once per key press. Example: [Choose the Keys](#choose-the-keys).
- `disabled?` (`(() => boolean)`): Whether a press can't start, and a held one stops repeating. Example: [Stop at a Limit](#stop-at-a-limit).
- `onPress?` (`((details: HoldDetails) => boolean | void)`): Runs as a press starts. Return `false` to ignore it. Example: [Choose Which Presses Count](#choose-which-presses-count).
- `onStep?` (`((details: RepeatDetails) => boolean | void)`): Runs once for each press, then every `repeat` milliseconds while it's held. Return `false` to stop repeating, like at a bound. Example: [Repeat While Held](#repeat-while-held).
- `onEnd?` (`((details: RepeatEndDetails) => void)`): Runs once when a press ends, released or canceled, and after a click's step. Example: [Stop at a Limit](#stop-at-a-limit).

### What the Callbacks Receive

| Field      | Where                                          | What It Is                                                                                        |
| ---------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `event`    | Every callback                                 | The event behind the call: the one that started the press, stepped it, or ended it.               |
| `input`    | Every callback                                 | What pressed: `mouse`, `touch`, `pen`, or `keyboard`. `bindRepeat` adds `click` for a bare click. |
| `count`    | `onHold`, `onStep`, and `bindRepeat`'s `onEnd` | Which run of the press this is, starting at 1. In `onEnd`, how many times the press stepped.      |
| `held`     | `bindHold`'s `onEnd`                           | Whether the press lasted past `delay`.                                                            |
| `canceled` | `bindHold`'s `onEnd`                           | Whether the press ended without a release.                                                        |

### Functions

| Function                  | What It Does                                                                                    |
| ------------------------- | ----------------------------------------------------------------------------------------------- |
| `bindHold(el, options)`   | Runs `onHold` once a press on `el` has been held. Returns a cleanup function.                   |
| `bindRepeat(el, options)` | Steps once as `el` is pressed, then keeps stepping while it's held. Returns a cleanup function. |

### Attributes

Both set these on the element.

| Name           | When                                                    |
| -------------- | ------------------------------------------------------- |
| `data-holding` | While the element is pressed.                           |
| `data-held`    | Once the press has lasted past `delay`, until it ends.  |
| `--hold-delay` | While bound. The delay as a CSS time, such as `1500ms`. |
