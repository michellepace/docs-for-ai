---
title: devIndicators
description: Configure the position and visibility of the Next.js development indicator with devIndicators.
url: "https://nextjs.org/docs/app/api-reference/config/next-config-js/devIndicators"
docs_index: /docs/llms.txt
lastUpdated: 2026-12-02
prerequisites:
  - "Configuration: /docs/app/api-reference/config"
  - "next.config.js: /docs/app/api-reference/config/next-config-js"
---

> For an index of all documentation, see [/docs/llms.txt](/docs/llms.txt).

Use `devIndicators` in `next.config` to set the initial position of the Next.js development indicator or hide it when idle.

See the [Next.js DevTools guide](/docs/app/guides/devtools) to open DevTools, move the indicator, and collapse diagnostic badges.

## Position

Set `devIndicators.position` in `next.config.ts` to choose where the indicator initially appears. The default is `bottom-left`.

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  devIndicators: {
    position: 'bottom-right', // 'bottom-left' | 'bottom-right' | 'top-left' | 'top-right'
  },
}

export default nextConfig
```

To change corners in the browser, drag the badge or use the [Position preference](/docs/app/guides/devtools#position).

## Hide the indicator

To hide the idle indicator, set `devIndicators` to `false`. Compile errors, runtime errors, and Insights still appear, and you can open the DevTools menu whenever a diagnostic badge is visible. To hide the indicator temporarily from the browser, use [Show indicator](/docs/app/guides/devtools#show-indicator) in Preferences.

```ts title="next.config.ts"
const nextConfig: NextConfig = {
  devIndicators: false,
}

export default nextConfig
```

## Troubleshooting

### Indicator not marking a route as static

See [Route information in DevTools](/docs/app/guides/devtools#route-information) for the Static/Dynamic label and how it relates to Cache Components.

## Version History

| Version   | Changes                                                                                                                                             |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.0.0` | `appIsrStatus`, `buildActivity`, and `buildActivityPosition` options have been removed.                                                             |
| `v15.2.0` | Improved on-screen indicator with new `position` option. `appIsrStatus`, `buildActivity`, and `buildActivityPosition` options have been deprecated. |
| `v15.0.0` | Static on-screen indicator added with `appIsrStatus` option.                                                                                        |

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/docs/llms.txt](/docs/llms.txt)