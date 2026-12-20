---
title: How to set up Playwright with Next.js
description: Learn how to set up Playwright with Next.js for End-to-End (E2E) Testing.
url: "https://nextjs.org/docs/app/guides/testing/playwright"
docs_index: /docs/llms.txt
lastUpdated: 2026-12-02
navTitle: "Playwright"
prerequisites:
  - "Guides: /docs/app/guides"
  - "Testing: /docs/app/guides/testing"
related:
  - /docs/app/guides/instant-navigation
---

> For an index of all documentation, see [/docs/llms.txt](/docs/llms.txt).

Playwright is a testing framework that lets you automate Chromium, Firefox, and WebKit with a single API. You can use it to write **End-to-End (E2E)** testing. This guide will show you how to set up Playwright with Next.js and write your first tests.

## Quickstart

The fastest way to get started is to use `create-next-app` with the [with-playwright example](https://github.com/vercel/next.js/tree/canary/examples/with-playwright). This will create a Next.js project complete with Playwright configured.

**pnpm**

```bash
pnpm create next-app --example with-playwright with-playwright-app
```

**npm**

```bash
npx create-next-app@latest --example with-playwright with-playwright-app
```

**yarn**

```bash
yarn create next-app --example with-playwright with-playwright-app
```

**bun**

```bash
bun create next-app --example with-playwright with-playwright-app
```

## Manual setup

To install Playwright, run the following command:

**pnpm**

```bash
pnpm create playwright
```

**npm**

```bash
npm init playwright
```

**yarn**

```bash
yarn create playwright
```

**bun**

```bash
bun create playwright
```

This will take you through a series of prompts to set up and configure Playwright for your project, including adding a `playwright.config.ts` file. Please refer to the [Playwright installation guide](https://playwright.dev/docs/intro#installation) for the step-by-step guide.

## Creating your first Playwright E2E test

Create two new Next.js pages:

```tsx title="app/page.tsx"
import Link from 'next/link'

export default function Page() {
  return (
    <div>
      <h1>Home</h1>
      <Link href="/about">About</Link>
    </div>
  )
}
```

```tsx title="app/about/page.tsx"
import Link from 'next/link'

export default function Page() {
  return (
    <div>
      <h1>About</h1>
      <Link href="/">Home</Link>
    </div>
  )
}
```

Then, add a test to verify that your navigation is working correctly:

```ts title="tests/example.spec.ts"
import { test, expect } from '@playwright/test'

test('should navigate to the about page', async ({ page }) => {
  // Start from the index page (the baseURL is set via the webServer in the playwright.config.ts)
  await page.goto('http://localhost:3000/')
  // Find an element with the text 'About' and click on it
  await page.getByRole('link', { name: 'About' }).click()
  // The new URL should be "/about" (baseURL is used there)
  await expect(page).toHaveURL('http://localhost:3000/about')
  // The new page should contain an h1 with "About"
  await expect(page.getByRole('heading', { level: 1 })).toContainText('About')
})
```

> **Good to know:**
>
> You can use `page.goto("/")` instead of `page.goto("http://localhost:3000/")`, if you add [`"baseURL": "http://localhost:3000"`](https://playwright.dev/docs/api/class-testoptions#test-options-base-url) to the `playwright.config.ts` [configuration file](https://playwright.dev/docs/test-configuration).

### Testing routes preserved by Cache Components

With Cache Components, previous pages remain hidden in the DOM after client-side navigation. Test locators can match elements in both visible and hidden routes. Use visibility-aware locators. See [Testing preserved UI](/docs/app/guides/preserving-ui-state#testing) for examples and locator behavior.

### Running your Playwright tests

Playwright will simulate a user navigating your application using three browsers: Chromium, Firefox and WebKit, this requires your Next.js server to be running. We recommend running your tests against your production code to more closely resemble how your application will behave.

Run `npm run build` and `npm run start`, then run `npx playwright test` in another terminal window to run the Playwright tests.

> **Good to know:**
>
> Alternatively, you can use the [`webServer`](https://playwright.dev/docs/test-webserver/) feature to let Playwright start the development server and wait until it's fully available.

#### Testing standalone output

With `output: 'standalone'`, run `npm run build` and [copy the static assets into the standalone folder](/docs/app/api-reference/config/next-config-js/output#running-standalone-output). Then run `npx playwright test` with this configuration to test the generated server:

```ts title="playwright.config.ts"
import { defineConfig } from '@playwright/test'

const baseURL = 'http://localhost:3000'

export default defineConfig({
  webServer: {
    command: 'node .next/standalone/server.js',
    env: { HOSTNAME: 'localhost', PORT: '3000' },
    url: baseURL,
  },
  use: { baseURL },
})
```

### Running Playwright on Continuous Integration (CI)

Playwright will by default run your tests in the [headless mode](https://playwright.dev/docs/ci#running-headed). To install all the Playwright dependencies, run `npx playwright install-deps`.

You can learn more about Playwright and Continuous Integration from these resources:

- [Next.js with Playwright example](https://github.com/vercel/next.js/tree/canary/examples/with-playwright)
- [Playwright on your CI provider](https://playwright.dev/docs/ci)
- [Playwright Discord](https://discord.com/invite/playwright-807756831384403968)

## Testing instant navigations

If you're using [Cache Components](/docs/app/api-reference/config/next-config-js/cacheComponents), the `instant()` helper from `@next/playwright` lets you assert what is visible immediately after a navigation, before any dynamic content streams in. The helper is experimental.

> **Good to know:**
>
> The callback tests the same UI you can inspect with **Pause on navigations** in the [Navigation Inspector](/docs/app/guides/instant-navigation#visualize-loading-states-with-the-nextjs-devtools). When the callback finishes, `instant()` releases the pause, like clicking **Resume**.

### Installing the helper

Add the helper to the package that runs your Playwright checks:

**pnpm**

```bash
pnpm add -D @next/playwright
```

**npm**

```bash
npm install -D @next/playwright
```

**yarn**

```bash
yarn add -D @next/playwright
```

**bun**

```bash
bun add -D @next/playwright
```

With Cache Components enabled, you can use the helper in `next dev` without additional configuration. For `next build` and `next start`, enable the testing API as shown in [Production builds](#production-builds).

You can also pass a `Page` from `playwright` or `playwright-core` to `instant()` in a standalone script. The `@playwright/test` runner is optional.

### Initial page loads

On an initial page load or reload, `instant()` lets you test the route's static shell while dynamic server content remains paused:

```ts highlight={5-15} title="e2e/initial-load.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('shows the initial shell', async ({ page, baseURL }) => {
  await instant(
    page,
    async () => {
      await page.goto('/dashboard')
      await expect(
        page.getByRole('heading', { name: 'Dashboard' })
      ).toBeVisible()
    },
    { baseURL }
  )
})
```

Pass Playwright's configured `baseURL` so the helper can set up the pause before `page.goto()`. Inside the callback, assert on the static content and loading states. After `instant()` returns, dynamic content can stream in and you can assert on the completed page.

### Client navigations

On a client navigation, `instant()` lets you test the destination's prefetched UI. Click a link inside the callback:

```ts highlight={7-11} title="e2e/navigation.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('shows the dashboard shell', async ({ page }) => {
  await page.goto('/')

  await instant(page, async () => {
    await page.getByRole('link', { name: 'Dashboard' }).click()
    await page.waitForURL((url) => url.pathname === '/dashboard')
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible()
  })
})
```

The prefetched UI can contain more than the initial static shell, depending on the link's [prefetch configuration](/docs/app/guides/optimizing-prefetching). If all the page's content is cached or prefetched, you can assert on the whole page inside the callback. Check any remaining dynamic content after `instant()` returns.

Wait for the destination URL before asserting on its UI. Otherwise, a shared selector could match the source page before the navigation completes. If the destination cannot appear while dynamic content is paused, the URL wait times out and the test fails.

Cache Components can preserve previous pages hidden in the DOM. Use `getByRole`, which excludes hidden elements by default, or filter other locators with `.filter({ visible: true })`. See [Testing preserved UI](/docs/app/guides/preserving-ui-state#testing).

### Production builds

The testing API is available automatically in `next dev` with Cache Components. To test a production build, enable [`experimental.exposeTestingApiInProductionBuild`](/docs/app/api-reference/config/next-config-js/exposeTestingApiInProductionBuild) only for the test server:

**TypeScript**

```ts highlight={3,8} title="next.config.ts" 
import type { NextConfig } from 'next'

const exposeTestingApi = process.env.EXPOSE_TESTING_API === '1'

const nextConfig: NextConfig = {
  cacheComponents: true,
  experimental: {
    exposeTestingApiInProductionBuild: exposeTestingApi,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={1,7} title="next.config.js" 
const exposeTestingApi = process.env.EXPOSE_TESTING_API === '1'

/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
  experimental: {
    exposeTestingApiInProductionBuild: exposeTestingApi,
  },
}

module.exports = nextConfig
```

Set `EXPOSE_TESTING_API=1` when you build and start the test server.

```bash title="Terminal"
EXPOSE_TESTING_API=1 pnpm build
EXPOSE_TESTING_API=1 pnpm start
```

Keep this option disabled on user-facing production deployments.

### Parameters

```ts
function instant<T>(
  page: Page,
  callback: () => Promise<T>,
  options?: { baseURL?: string }
): Promise<T>
```

| Parameter         | Description                                                                                                            |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `page`            | The Playwright page to navigate and inspect.                                                                           |
| `callback`        | An async function containing navigation actions and assertions. Dynamic server content stays paused until it finishes. |
| `options.baseURL` | The application URL. Required before the first page load. Defaults to `page.url()` once a page has loaded.             |

The returned promise resolves with the callback's result or rejects with its error. The helper releases the pause when the callback finishes, including when an assertion fails.

### Request interception in development

Playwright lets you intercept network requests with [`page.route()`](https://playwright.dev/docs/api/class-page#page-route) or [`browserContext.route()`](https://playwright.dev/docs/api/class-browsercontext#browser-context-route). For example, a test can delay a response to inspect a loading state or return an error to see how the page handles a failed request.

Registering either handler disables the browser's HTTP cache, even if no request matches. Chromium then sends `Cache-Control: no-cache` on requests, including the initial page load. When `next dev` receives that header, it [bypasses server caches](/docs/messages/cache-bypass-in-dev) and skips [Instant Navigation validation](/docs/messages/instant-navigation-validation) for that request. A test can pass without reporting that the navigation blocks.

- **To check a loading state during navigation**, wrap the page load or link click in [`instant()`](#testing-instant-navigations) instead of delaying a request. Assert on the loading UI inside the callback, then check the finished page after the callback returns. The [Instant Navigation guide](/docs/app/guides/instant-navigation#prevent-regressions-with-e2e-tests) shows both kinds of navigation.
- **To simulate a failed request**, keep the route handler. To validate navigation to the same page, open it in a fresh browser context without interception. If the route blocks, the browser or the `next dev` terminal shows [what blocked it](/docs/app/guides/instant-navigation#fixing-a-navigation-that-blocks).

### Limitations

- If a route has no static shell, `instant()` cannot display it and Next.js releases the pause. Open the route outside `instant()` in `next dev` to see what blocked it. See [Fixing a navigation that blocks](/docs/app/guides/instant-navigation#fixing-a-navigation-that-blocks).
- These tests assume a warm cache and check which UI can render before dynamic server content arrives. They do not measure cold-cache loading time or prefetch latency.
- The pause applies to the browser context. Nested or concurrent `instant()` calls in the same context throw an error. Use separate contexts for concurrent tests.
- The pause holds back dynamic server content but allows hydration to continue. Client Components that do not need that content may already be visible when assertions run.
- The pause uses a cookie scoped to the hostname, not the port. Avoid using it across different applications on the same hostname in one browser context.

### Search-parameter updates

Changing only search parameters updates the existing page. If the update suspends on data that was not prefetched, React can keep the previous content visible instead of showing a fallback.

`instant()` holds that data until the callback finishes. Waiting for the updated URL or content inside the callback can therefore time out even when ordinary navigation works. If retaining content is the intended experience, test [pending feedback](/docs/app/guides/interactive-apps#step-3-filter-with-pending-feedback) and the completed update without the pause. A search-parameter update can still be instant when the content it needs is already available.

Learn more about testing instant navigations.

- [Instant navigation](/docs/app/guides/instant-navigation): Learn how to structure your app to prefetch and prerender more content, providing instant page loads and client navigations.

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/docs/llms.txt](/docs/llms.txt)