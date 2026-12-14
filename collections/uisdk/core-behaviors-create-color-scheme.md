# createColorScheme

Let people choose a light or dark look, or follow whatever their system uses.

`createColorScheme` lets people choose how your app looks: light, dark, or whatever their device uses. It's behind the theme button in a site's header, the appearance settings of an app, and the theme menu of a code editor. While the choice is System, it follows the device and tells you which scheme is on screen.

Press the sun or moon button in the header to switch the site between light and dark, then reload the page. Your choice stays. Switch back to what your system uses and the site follows the system again. Tab to the button and press Enter or Space to switch from the keyboard.

## What It Does

You keep one choice: `"system"`, `"light"`, or `"dark"`. `createColorScheme` takes care of the rest:

- **The system's preference.** It reads the browser's `prefers-color-scheme` and hears when it changes, so System follows the device. A choice of Light or Dark stays put.
- **What shows.** Its state says which scheme is on screen, so a button can show a sun or a moon.
- **Styling from the first paint.** The choice goes on a `data-color-scheme` attribute. CSS styles by it and handles System before any script runs.
- **Saving.** With a storage, the choice is kept for the next visit, and tabs that share it stay in step.
- **Changes you can stop.** `onValueChange` hears each change first and can keep the current scheme.
- **One listener.** Every color scheme on a window shares one media query and one `change` listener, so a page can have several.

## Use It

Import `createColorScheme` from `@ui-sdk/core`. Create it in its own module, outside any component, so every part of your app shares the same one.

### Create the Color Scheme

`createColorScheme` uses [`createPreference`](/docs/core/behaviors/create-preference) internally. Its choice starts with these options:

```ts
const choice = createPreference({
  values: ["system", "light", "dark"],
  defaultValue: "system",
  attribute: "data-color-scheme",
})
```

That holds the choice. `createColorScheme` also reads the browser's preferred scheme and works out which scheme to use. For your app, use the helper, with a storage to remember the choice:

```ts title="color-scheme.ts"
import { createColorScheme, createLocalStorage } from "@ui-sdk/core"

const colorScheme = createColorScheme({
  storage: createLocalStorage("color-scheme"),
})

export { colorScheme }
```

It has the same `set`, `subscribe`, and `follow` as a preference, and the same cancelable `onValueChange` callback.

### Put It on the Page

Pass it to your framework's [`Preferences` component](/docs/components/preferences), alongside your other preferences. It puts `data-color-scheme` on its own element. Add `global: true` to put it on `<html>` instead, for a page that styles by it everywhere:

```ts
const colorScheme = createColorScheme({
  storage: createLocalStorage("color-scheme"),
  global: true,
})
```

[`createPreference`](/docs/core/behaviors/create-preference) shows `Preferences` in each framework.

### Style by the Attribute

Map `data-color-scheme` to the CSS `color-scheme` property. Use `light-dark()` to choose each color:

```css
:root,
[data-color-scheme="system"] {
  color-scheme: light dark;
}

[data-color-scheme="light"] {
  color-scheme: light;
}

[data-color-scheme="dark"] {
  color-scheme: dark;
}

:root,
[data-color-scheme] {
  --background: light-dark(oklch(1 0 0), oklch(0.145 0 0));
  --foreground: light-dark(oklch(0.145 0 0), oklch(0.985 0 0));
}
```

For `"system"`, the browser chooses the scheme. Form controls and scrollbars follow it too. Declare the color variables on each element with its own scheme, so a dark sidebar can use different colors from the page. This also keeps the colors right in Next.js, whose build turns `light-dark()` into variables that these `color-scheme` rules set.

For a page with one global scheme, Tailwind's `dark:` variant can handle both Dark and System:

```css
@custom-variant dark {
  &:where([data-color-scheme="dark"], [data-color-scheme="dark"] *) {
    @slot;
  }
  @media (prefers-color-scheme: dark) {
    &:where([data-color-scheme="system"], [data-color-scheme="system"] *) {
      @slot;
    }
  }
}
```

### Read It in a Primitive

A [primitive](/docs/core/kernel/define-a-primitive) keeps the color scheme in its own state. Start with `initialState`, so server rendering and hydration agree, and call `follow` from the root's `bind`:

```ts
state: () => ({ colorScheme: colorScheme.initialState }),
```

```ts
root: slot({
  attrs: (state) => ({ "data-color-scheme": state.colorScheme.value }),
  bind: (_el, part) => colorScheme.follow(part.store, "colorScheme"),
}),
```

`initialState` is what the server and the first client render show: `defaultValue`, with `initial` as the browser's preference. The state starts there, catches up a microtask later, once hydration is done, and follows every change after that. `follow` returns the cleanup for `bind`.

The appearance panel and the editor below put the attribute on their root this way. The header on top passes its color scheme to `Preferences` instead, so a saved choice shows before hydration, and reads the state only for its button.

Change the scheme from the primitive's `api`. The header's button flips what shows, and goes back to System when the new scheme is the one the system uses:

```ts
toggle(event?: Event) {
  const { system, resolved } = context.store.get().colorScheme
  const next = resolved === "dark" ? "light" : "dark"
  colorScheme.set(next === system ? "system" : next, {
    reason: "toggle-press",
    event,
  })
},
```

## Choose a Color Scheme

Call `colorScheme.set("dark")` to choose Dark. Call `colorScheme.set("system")` to follow the browser again. The default is `"system"`. An explicit Light or Dark choice stays the same when the browser's preference changes.

Choose Light or Dark. Choose Default (System), then change your system's color scheme to see it follow.

`set` returns `true` when the scheme changes, and `false` when it's already that scheme or `onValueChange` canceled it. The second argument carries the `reason` and `event` that `onValueChange` receives. The reason is `imperative` unless you pass one. [Handle Changes](/docs/core/kernel/handle-changes) covers these details.

## Read the Color Scheme

`get()` returns three fields:

| Field      | What It Tells You                                                                      |
| ---------- | -------------------------------------------------------------------------------------- |
| `value`    | The app's choice: `"system"`, `"light"`, or `"dark"`.                                  |
| `system`   | The browser's preference: `"light"`, `"dark"`, or `"unknown"` when it isn't known yet. |
| `resolved` | The scheme to use: `value`, or `system` when the choice is `"system"`.                 |

For example, choosing Light while the browser prefers Dark gives `{ value: "light", system: "dark", resolved: "light" }`.

`system` is `"unknown"` on the server, before hydration, and in browsers without `prefers-color-scheme`. Use `value` for your CSS attribute, so CSS can handle `"system"` before JavaScript runs. [Style by the Attribute](#style-by-the-attribute) shows how.

`get()` returns the same object until something changes. To hear every change, to the choice or to the browser's preference, use `subscribe`. It returns the function that stops it:

```ts
const stop = colorScheme.subscribe(({ resolved }) => {
  console.log(resolved)
})
```

## Follow the Browser's Scheme

`onSystemValueChange` reports browser changes while something subscribes or follows:

```ts
const colorScheme = createColorScheme({
  onSystemValueChange: (value) => console.log(value),
})
```

Use `onValueChange` for the app's choice and `onSystemValueChange` for the browser's preference. Browser changes can't be canceled.

## Remember the Choice

Pass a [storage](/docs/core/storage) to keep the choice between visits. With `createLocalStorage` or `createSessionStorage`, the saved choice is read back once something subscribes or follows, after hydration, and `onValueChange` receives the reason `"restore"`. A choice saved in another tab, or by another storage with the same key, arrives with `"storage-sync"`. A saved value that isn't a scheme is ignored.

A cookie from `createCookieStorage` is read as the color scheme is created, on the server too, so the saved choice renders from the first render. [`createPreference`](/docs/core/behaviors/create-preference) explains each storage.

## Give Part of the Page Its Own Scheme

Create one color scheme for each part of the page that has its own look, like the page and a code editor. Each puts its own `data-color-scheme` on its element, and the colors under it follow that scheme. Pass `defaultValue` to start somewhere other than System:

```ts
const editorScheme = createColorScheme({ defaultValue: "dark" })
```

`defaultValue` is also the choice a server read from a cookie, when you want to pass it in yourself.

## Inside a Frame

Pass `view` to read an iframe's browser preference:

```ts
const colorScheme = createColorScheme({ view: frame.contentWindow! })
```

## Render on the Server

Pass the color scheme to `Preferences`. Its inline script puts a choice saved in localStorage or sessionStorage on `data-color-scheme` before the page paints, so CSS shows it from the start. Content that reads the state catches up after hydration. [`createPreference`](/docs/core/behaviors/create-preference) explains the script.

### Browser Preferences on the Server

When content depends on the system's color scheme, a supporting browser can send it in the `Sec-CH-Prefers-Color-Scheme` request header. Ask for it with these response headers:

```http
Accept-CH: Sec-CH-Prefers-Color-Scheme
Critical-CH: Sec-CH-Prefers-Color-Scheme
Vary: Sec-CH-Prefers-Color-Scheme
```

`Critical-CH` asks a supporting browser to retry a request that was missing the hint. `Vary` tells caches that the response depends on it. See [color-scheme client hints](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-CH-Prefers-Color-Scheme) for browser support.

Read the header with `colorSchemeOf` and pass it as `initial`:

```ts
import { colorSchemeOf, createColorScheme } from "@ui-sdk/core"

const colorScheme = createColorScheme({
  initial: colorSchemeOf(request.headers.get("Sec-CH-Prefers-Color-Scheme")),
})
```

`colorSchemeOf` reads the hint with or without quotes, and returns `"unknown"` when the header is missing or says something else. Keep CSS handling for `"system"` so styles still follow the browser. Share the same `initial` value with the browser when hydrating.

Create color schemes from a request's cookies or hints per request. This keeps one visitor's choices separate from another's.

## Examples

### Appearance Settings

A settings panel with System, Light and Dark, each with a small preview. The choice is a radio group whose `value` comes from the followed state, and its change calls `set`. Each preview has its own `data-color-scheme`, so it shows its scheme whatever the panel uses, and the System card reads `system` to say what the device uses right now.

Choose Light or Dark and the panel changes with it. Choose System to follow your device. Tab to the choices and use the arrow keys to move between them.

### Code Editor

An editor with a theme of its own. It has a second color scheme with `defaultValue: "dark"`, followed by the editor's root, so its colors and its theme menu change while the rest of the page stays as it is.

Pick Light, Dark or System from the Theme menu. Type in the editor to try it. Tab to the menu and press Enter or the Down arrow to open it.

## API Reference

### Options

- `defaultValue?` (`ColorSchemeValue`): The scheme the app starts with, like a choice saved in a cookie that the server read. Example: [Give Part of the Page Its Own Scheme](#give-part-of-the-page-its-own-scheme).
- `initial?` (`SystemColorScheme`): The browser's preference the server and the first client render assume, so hydration matches. Read the request's `Sec-CH-Prefers-Color-Scheme` hint with `colorSchemeOf`. Example: [Browser Preferences on the Server](#browser-preferences-on-the-server).
- `onValueChange?` (`((value: ColorSchemeValue, details: ChangeDetails<ChangeReason>) => void)`): Called before the app's scheme changes. `details.cancel()` keeps the current one. Example: [Choose a Color Scheme](#choose-a-color-scheme).
- `onSystemValueChange?` (`((value: "light" | "dark") => void)`): Called when the browser's preference changes, while something subscribes or follows. Example: [Follow the Browser's Scheme](#follow-the-browsers-scheme).
- `storage?` (`object`): Where the choice is kept between visits, from `createLocalStorage`, `createSessionStorage` or `createCookieStorage`. A cookie the server reads renders from the first render; the others are read back once something subscribes or follows, after hydration, with the reason `"restore"`. Example: [Remember the Choice](#remember-the-choice).
- `global?` (`boolean`): Whether `Preferences` puts `data-color-scheme` on `<html>`, for a page that styles by it everywhere. Otherwise it goes on the `Preferences` element. Example: [Put It on the Page](#put-it-on-the-page).
- `view?` (`Window`): The window to read, like an iframe's. Defaults to the page's window. Example: [Inside a Frame](#inside-a-frame).

### State

- `value` (`ColorSchemeValue`): What the app chose. `"system"` follows the browser's preference. Example: [Read the Color Scheme](#read-the-color-scheme).
- `system` (`SystemColorScheme`): What the browser prefers. Example: [Read the Color Scheme](#read-the-color-scheme).
- `resolved` (`SystemColorScheme`): What shows: `value`, or `system` when `value` is `"system"`. Example: [Read the Color Scheme](#read-the-color-scheme).

### Methods

- `initialState` (`ColorSchemeState`): What the server and the first client render show: `defaultValue`, with `initial` as the browser's preference. Example: [Read It in a Primitive](#read-it-in-a-primitive).
- `get` (`() => ColorSchemeState`): What the color scheme knows now. The same object until something changes. Example: [Read the Color Scheme](#read-the-color-scheme).
- `set` (`(next: "dark" | "light" | "system", change?: { reason?: ChangeReason; event?: Event; }) => boolean`): Changes the app's scheme, through `onValueChange`, which can cancel it. The reason defaults to `"imperative"`. Returns whether it changed. Example: [Choose a Color Scheme](#choose-a-color-scheme).
- `subscribe` (`(listener: (state: ColorSchemeState) => void) => () => void`): Hears every change, to the app's scheme or the browser's preference. Returns the function that stops it. Example: [Read the Color Scheme](#read-the-color-scheme).
- `follow` (`<Key extends string>(store: ColorSchemeStore<Key>, key: Key) => () => void`): Keeps `key` in a store set to the color scheme's state. Call it from a part's `bind`: the state starts at `initialState`, catches up a microtask later, once hydration is done, and follows every change after that. Returns the cleanup for `bind`. Example: [Read It in a Primitive](#read-it-in-a-primitive).

### Functions

| Function              | What It Does                                                                                                  |
| --------------------- | ------------------------------------------------------------------------------------------------------------- |
| `colorSchemeOf(hint)` | The browser's preference a `Sec-CH-Prefers-Color-Scheme` header reports: `"light"`, `"dark"`, or `"unknown"`. |
