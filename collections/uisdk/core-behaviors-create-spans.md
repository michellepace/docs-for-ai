# createSpans

Draw, move, and resize ranges on tracks, like events on a calendar or clips on a timeline.

`createSpans` is for anything with a start and an end that sits on a track: an event on a day, a booking in a room, a phase on a roadmap, a clip in a video. People draw a new span by dragging across empty space, drag a span to move it, and pull its ends to make it longer or shorter.

Drag down an empty stretch of a day to add an event, or click for an hour. Drag an event to another time or day, and pull its bottom edge to change how long it runs. Focus one and press Delete to remove it.

## What It Does

You keep the spans in state as an array. Each one has an `id`, the `track` it sits on, and a `start` and `end` in whatever units you choose: minutes, days, seconds. `createSpans` changes that array for you:

- **Drawing.** A drag on an empty stretch of track draws a new span. A click can make one of a set length.
- **Moving and resizing.** Dragging a span moves it along its track or onto another one. Dragging an edge changes where it starts or ends.
- **Keyboard.** Arrow keys move the focused span a step, Shift with an arrow moves its end, and Delete removes it.
- **Snapping and limits.** Starts and ends land on a step, stay inside the track, and keep to the shortest and longest lengths you allow.
- **Overlaps.** Spans can share a track side by side, or you can keep them from overlapping at all.
- **Announcements.** Screen readers hear each change.

## Use It

Import `createSpans` from `@ui-sdk/core`. It lives in a [primitive](/docs/core/kernel/define-a-primitive)'s `api`, next to the state it changes.

### Keep Spans in State

Add your own fields to `Span`, such as a title. Keep the spans in an array, with a second field for the drag in progress that starts at `null`:

```ts
type Booking = Span & { title: string }

type RoomsState = {
  bookings: Booking[]
  draft: SpansDraft<Booking> | null
}
```

### Add the Behavior

Call `createSpans` in `api`. `min` and `max` are where every track starts and ends, in your units. Here that's 9:00 to 17:00 in minutes from midnight:

```ts
let booked = 0

const spans = createSpans<RoomsState, Booking>(context, {
  key: "bookings",
  draft: "draft",
  set: (value, details) => change("bookings", value, details),
  axis: "x",
  min: () => 9 * 60,
  max: () => 17 * 60,
  step: () => 30,
  create: (span) => ({ ...span, id: `booking-${++booked}`, title: "New" }),
})
```

`set` is how the behavior asks for the new array, so connect it to your [change](/docs/core/kernel/handle-changes#changes). `axis` is the direction tracks run: `"x"` across, like the rooms here, or `"y"` down, like the days of a calendar. `create` turns a drawn range into one of your spans, with a new `id` and anything else it needs.

### Connect Tracks and Spans

A track is the strip spans sit on. Bind its element, and hand it presses on empty space:

```ts
room: slot<{ value: string }>({
  props: { value: "string" },
  attrs: () => ({
    style: "position:relative;touch-action:none;user-select:none",
  }),
  on: {
    pointerdown: (event, { api, key }) => api.spans.trackPointerdown(event, key),
  },
  bind: (el, { api, key }) => api.spans.bindTrack(el, key),
}),
```

A span places itself with `spanStyle` and hands the behavior its presses and keys:

```ts
booking: slot<{ value: string }>({
  props: { value: "string" },
  attrs: (state, { api, key }) => {
    const booking = api.spans.spans(state).find((other) => other.id === key)!
    return {
      tabindex: "0",
      ...api.spans.spanAttrs(state, key),
      style: api.spans.spanStyle(booking),
    }
  },
  on: {
    pointerdown: (event, { api, key }) => api.spans.spanPointerdown(event, key),
    keydown: (event, { api, key }) => api.spans.keydown(event, key),
  },
  bind: (el, { api, key }) => api.spans.bindSpan(el, key),
}),
```

Render the spans from `spans.spans(state)`. It returns the spans as they look right now, so a span follows the pointer while it's dragged. Give each span an accessible name that says what it is and when.

To let people resize a span, put an element inside it with `data-span-edge="start"` or `data-span-edge="end"`. A press on that element pulls that end.

Drag on an empty stretch to book a room. Drag a booking to move it, or its end to resize it. Values snap to half hours, and bookings can't overlap.

`spanAttrs` adds `data-dragging`, `data-resizing`, or `data-drawing` while a pointer is at work, so you can style a span in motion.

## Snap to a Step

`step` is what every start and end lands on, and how far an arrow key moves a span. It's 1 by default:

```ts
step: () => 30,
```

## Limit How Long a Span Runs

`minSize` and `maxSize` set the shortest and longest span. `size` is the length a click on an empty track creates:

```ts
minSize: () => 60,
maxSize: () => 180,
size: () => 60,
```

The shortest span is one step unless you set `minSize`. Without `size`, a click on empty space leaves the track as it is and only a drag draws.

Drag down a day to draw an event, or click for an hour. Move or resize events between one and three hours. Hold a drag near the top or bottom to scroll.

A drag near the edge of a scrolling container scrolls it. `createAutoScroll` takes the [same options as other drags](/docs/core/behaviors/create-auto-scroll), or `false` to turn it off.

## Decide How Spans Share a Track

Spans can overlap by default. For bookings and anything else that needs its own time, set `overlap` to `false`, and a drag stops where it would run into a neighbor:

```ts
overlap: false,
```

When overlaps are welcome, as on a calendar, `stackSpans` works out a lane for each span so they sit side by side:

```ts
const lanes = stackSpans(plans.filter((other) => other.track === plan.track))
const style = spans.spanStyle(plan, lanes.get(plan.id))
```

## Order the Tracks

Arrow keys across the tracks move a span to the next one. Tracks follow their order on the page. Pass `tracks` to set the order yourself:

```ts
tracks: () => ["Mon", "Tue", "Wed"],
```

## Keep a Span in Place

`disabled` locks a span against the pointer and the keyboard:

```ts
disabled: (booking) => booking.id === "board",
```

## Change Spans from Code

`update` and `remove` change a span from a form or a button:

```ts
spans.update("standup", { start: booking.start + 30, end: booking.end + 30 })
spans.update("standup", { end: booking.end + 30 })
spans.remove("standup")
```

`update` follows the same range and overlap rules as a drag, and both return whether the change went through. `disabled` is a rule for people, so code can still change a locked span. To check a time before offering it, `isSpanFree(bookings, proposed)` tells you whether a range is clear of the others on its track.

Move, lengthen, or delete Standup with the buttons. Book noon checks whether the room is free. The board meeting is locked, and leaving the window during a drag cancels it.

`spans.cancel()` ends a drag and puts its span back, which is useful when the window loses focus mid-drag.

## Read a Track

A few methods help with what you draw around the spans. `spansOn(state, track)` returns one track's spans. `valueAt(track, x, y)` converts a pointer position to a value on that track, snapped to the step, for a hover line or a "new event here" hint. `action(state, id)` says what a pointer is doing to a span: `draw`, `move`, or `resize`.

## Respond to a Change

`set` receives the new array and a `details` object. `details.id` is the span that changed, and `details.action` is what happened to it: `draw`, `move`, `resize`, or `delete`. `details.reason` says how:

| Reason         | When                                      |
| -------------- | ----------------------------------------- |
| `drag`         | A pointer drew, moved, or resized a span. |
| `move-key`     | An arrow key moved or resized it.         |
| `remove-press` | Delete or Backspace removed it.           |
| `imperative`   | Your code called `update` or `remove`.    |

A drag commits once, on drop. Return `false` from `set` to refuse a change, and the span goes back.

## What's Read Out

Screen readers hear each change, such as "Added Standup, Atlas, 9:30 to 11:00." `label` describes a span, and `message` writes the sentence:

```ts
label: (booking) =>
  `${booking.title}, ${booking.track}, ${hour(booking.start)} to ${hour(booking.end)}`,
```

`message` receives the `type` of change, the `span`, and its `label`. The type is `draw`, `move`, `resize`, `delete`, or `cancel` when a drag was put back. `spansMessage` is the default wording, in English.

## Examples

### Roadmap

Teams down the side and eight weeks across. Phases snap to whole weeks and can't overlap, so each team has one thing at a time. Both ends of a phase have an edge to pull.

Drag a phase to another week or another team. Pull either end to change how long it runs, or drag across an empty stretch to plan a new one.

### Video Timeline

Clips on three layers, measured in seconds. `minSize` keeps a clip at least two seconds long, the logo is `disabled`, and a clip shows its length while you trim it. This timeline leaves out `create`, so empty space stays empty.

Pull the start or end of a clip to trim it, and watch its length. Drag a clip along its layer or onto another. The logo is locked.

## Keyboard

For tracks that run across. When tracks run down, swap the arrows: Up and Down move a span along its track, and Left and Right change tracks.

| Key                    | What It Does                                 |
| ---------------------- | -------------------------------------------- |
| Left and Right         | Move the span one `step` along its track.    |
| Shift + Left or Right  | Move the span's end one `step`.              |
| Up and Down            | Move the span to the previous or next track. |
| Delete or Backspace    | Remove the span.                             |
| Escape, while dragging | End the drag and put the span back.          |

Each key press commits right away. On a right to left page, Left and Right swap.

## API Reference

### Options

- `key` (`keyof State & string`): The state key that holds the spans, an array of `Span`. Example: [Add the Behavior](#add-the-behavior).
- `draft` (`keyof State & string`): The state key that holds the `SpansDraft` while a pointer drags. Start it at `null`. Example: [Add the Behavior](#add-the-behavior).
- `set` (`(value: S[], details: { reason: SpansReason; event?: Event; id: string; action: SpanAction; }) => boolean`): Asks for the new spans and returns whether they went through. Pass the primitive's change: `set: (value, details) => change("spans", value, details)`. Example: [Respond to a Change](#respond-to-a-change).
- `min?` (`(() => number)`): Where tracks start, in their units. Example: [Add the Behavior](#add-the-behavior).
- `max?` (`(() => number)`): Where tracks end. Example: [Add the Behavior](#add-the-behavior).
- `step?` (`(() => number)`): What every start and end snaps to, and what arrows move by. Example: [Snap to a Step](#snap-to-a-step).
- `minSize?` (`(() => number)`): The shortest a span can be. Example: [Limit How Long a Span Runs](#limit-how-long-a-span-runs).
- `maxSize?` (`(() => number)`): The longest a span can be. Example: [Limit How Long a Span Runs](#limit-how-long-a-span-runs).
- `axis?` (`"x" | "y"`): The direction tracks run: `y` down, like a calendar's days, or `x` across, like a Gantt chart's rows. Example: [Add the Behavior](#add-the-behavior).
- `tracks?` (`(() => string[])`): The tracks in the order the arrows across them go through. Defaults to the bound tracks in document order. Example: [Order the Tracks](#order-the-tracks).
- `overlap?` (`boolean`): Whether spans on one track can overlap. When they can't, a drag stops where it would. Example: [Decide How Spans Share a Track](#decide-how-spans-share-a-track).
- `create?` (`((span: Span) => S | null)`): Makes the span a press on a track starts to draw, with a new `id` and anything else it needs, like a title, or returns `null` to not draw. Runs on every press on an empty stretch of track. Without it, nothing is drawn. Example: [Add the Behavior](#add-the-behavior).
- `size?` (`(() => number | undefined)`): How long a span a click on an empty track makes. Without it, a click makes none. Example: [Limit How Long a Span Runs](#limit-how-long-a-span-runs).
- `disabled?` (`((span: S) => boolean)`): Whether a span can't change. Example: [Keep a Span in Place](#keep-a-span-in-place).
- `label?` (`((span: S) => string)`): What screen readers call a span, like `"Standup, Tuesday 9:00 to 9:30"`. Defaults to its track and range. Example: [What's Read Out](#whats-read-out).
- `message?` (`((message: SpansMessage<S>) => string)`): The text screen readers hear for each change. Defaults to English. Example: [What's Read Out](#whats-read-out).
- `createAutoScroll?` (`false | Omit<AutoScrollOptions, "ignore" | "onScroll">`): How a drag near a scroller's edge scrolls it, or `false` not to. Example: [Limit How Long a Span Runs](#limit-how-long-a-span-runs).

### Methods

`createSpans` returns these methods. Keep them on your `api` so slots can reach them.

| Method                           | What It Does                                                                 |
| -------------------------------- | ---------------------------------------------------------------------------- |
| `bindTrack(el, track)`           | Registers a track's element. Return its result from the track slot's `bind`. |
| `bindSpan(el, id)`               | Registers a span's element. Return its result from the span slot's `bind`.   |
| `trackPointerdown(event, track)` | Draws a span from a press on an empty stretch of track.                      |
| `spanPointerdown(event, id)`     | Moves a span, or resizes it when the press lands on an edge.                 |
| `keydown(event, id)`             | Moves, resizes, or removes a span from the keyboard. Returns whether it did. |
| `spans(state)`                   | The spans to render, including one that's mid-drag.                          |
| `spansOn(state, track)`          | One track's spans.                                                           |
| `spanStyle(span, lane?)`         | A span's position on its track, as a `style` value.                          |
| `spanAttrs(state, id)`           | A span's `data-span-id` and its drawing, dragging, or resizing state.        |
| `action(state, id)`              | What a pointer is doing to a span, or `undefined`.                           |
| `valueAt(track, x, y)`           | The value under a point on a track, snapped to the step.                     |
| `update(id, patch)`              | Changes a span. Returns whether it went through.                             |
| `remove(id)`                     | Removes a span. Returns whether it went through.                             |
| `cancel()`                       | Ends a drag and puts its span back.                                          |

`stackSpans(spans)` gives overlapping spans their lanes, and `isSpanFree(spans, proposed)` checks a range against the others on its track. Both are exported beside `createSpans`.
