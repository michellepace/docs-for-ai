---
title: next.config.js
description: Learn how to configure your application with next.config.js.
url: "https://nextjs.org/docs/app/api-reference/config/next-config-js"
docs_index: /docs/llms.txt
lastUpdated: 2025-11-04
prerequisites:
  - "API Reference: /docs/app/api-reference"
  - "Configuration: /docs/app/api-reference/config"
---

> For an index of all documentation, see [/docs/llms.txt](/docs/llms.txt).

Next.js can be configured through a `next.config.js` file in the root of your project directory (for example, by `package.json`) with a default export.

```js title="next.config.js"
// @ts-check

/** @type {import('next').NextConfig} */
const nextConfig = {
  /* config options here */
}

module.exports = nextConfig
```

## ECMAScript Modules

`next.config.js` is a regular Node.js module, not a JSON file. It gets used by the Next.js server and build phases, and it's not included in the browser build.

If you need [ECMAScript modules](https://nodejs.org/api/esm.html), you can use `next.config.mjs`:

```js title="next.config.mjs"
// @ts-check

/**
 * @type {import('next').NextConfig}
 */
const nextConfig = {
  /* config options here */
}

export default nextConfig
```

> **Good to know:**
>
> `next.config` with the `.cjs` or `.cts` extensions are currently **not** supported.

## Configuration as a Function

You can also use a function:

```js title="next.config.mjs"
// @ts-check

export default (phase, { defaultConfig }) => {
  /**
   * @type {import('next').NextConfig}
   */
  const nextConfig = {
    /* config options here */
  }
  return nextConfig
}
```

### Async Configuration

Since Next.js 12.1.0, you can use an async function:

```js title="next.config.js"
// @ts-check

module.exports = async (phase, { defaultConfig }) => {
  /**
   * @type {import('next').NextConfig}
   */
  const nextConfig = {
    /* config options here */
  }
  return nextConfig
}
```

### Phase

`phase` is the current context in which the configuration is loaded. You can see the [available phases](https://github.com/vercel/next.js/blob/5e6b008b561caf2710ab7be63320a3d549474a5b/packages/next/shared/lib/constants.ts#L19-L23). Phases can be imported from `next/constants`:

```js title="next.config.js"
// @ts-check

const { PHASE_DEVELOPMENT_SERVER } = require('next/constants')

module.exports = (phase, { defaultConfig }) => {
  if (phase === PHASE_DEVELOPMENT_SERVER) {
    return {
      /* development only config options here */
    }
  }

  return {
    /* config options for all phases except development here */
  }
}
```

## TypeScript

If you are using TypeScript in your project, you can use `next.config.ts` to use TypeScript in your configuration:

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  /* config options here */
}

export default nextConfig
```

The commented lines are the place where you can put the configs allowed by `next.config.js`, which are [defined in this file](https://github.com/vercel/next.js/blob/canary/packages/next/src/server/config-shared.ts).

However, none of the configs are required, and it's not necessary to understand what each config does. Instead, search for the features you need to enable or modify in this section and they will show you what to do.

> Avoid using new JavaScript features not available in your target Node.js version. `next.config.js` will not be parsed by Webpack or Babel.

This page documents all the available configuration options:

## Unit Testing (experimental)

Starting in Next.js 15.1, the `next/experimental/testing/server` package contains utilities to help unit test `next.config.js` files.

The `unstable_getResponseFromNextConfig` function runs the [`headers`](/docs/app/api-reference/config/next-config-js/headers), [`redirects`](/docs/app/api-reference/config/next-config-js/redirects), and [`rewrites`](/docs/app/api-reference/config/next-config-js/rewrites) functions from `next.config.js` with the provided request information and returns `NextResponse` with the results of the routing.

> The response from `unstable_getResponseFromNextConfig` only considers `next.config.js` fields and does not consider proxy or filesystem routes, so the result in production may be different than the unit test.

```js
import {
  getRedirectUrl,
  unstable_getResponseFromNextConfig,
} from 'next/experimental/testing/server'

const response = await unstable_getResponseFromNextConfig({
  url: 'https://nextjs.org/test',
  nextConfig: {
    async redirects() {
      return [{ source: '/test', destination: '/test2', permanent: false }]
    },
  },
})
expect(response.status).toEqual(307)
expect(getRedirectUrl(response)).toEqual('https://nextjs.org/test2')
```

- [adapterPath](/docs/app/api-reference/config/next-config-js/adapterPath): Configure a custom adapter for Next.js to hook into the build process.
- [agentFeedback](/docs/app/api-reference/config/next-config-js/agentFeedback): Enable a review flow for Next.js issue reports prepared by AI coding agents.
- [agentRules](/docs/app/api-reference/config/next-config-js/agentRules): Configure whether Next.js creates instructions for AI coding agents.
- [agentUpgrade](/docs/app/api-reference/config/next-config-js/agentUpgrade): Configure coding agent upgrades and reminders.
- [allowedDevOrigins](/docs/app/api-reference/config/next-config-js/allowedDevOrigins): Use \`allowedDevOrigins\` to configure additional origins that can request the dev server.
- [appDir](/docs/app/api-reference/config/next-config-js/appDir): Enable the App Router to use layouts, streaming, and more.
- [assetPrefix](/docs/app/api-reference/config/next-config-js/assetPrefix): Learn how to use the assetPrefix config option to configure your CDN.
- [authInterrupts](/docs/app/api-reference/config/next-config-js/authInterrupts): Learn how to enable the experimental \`authInterrupts\` configuration option to use \`forbidden\` and \`unauthorized\`.
- [basePath](/docs/app/api-reference/config/next-config-js/basePath): Use \`basePath\` to deploy a Next.js application under a sub-path of a domain.
- [cacheComponents](/docs/app/api-reference/config/next-config-js/cacheComponents): Learn how to enable the cacheComponents flag in Next.js.
- [cacheHandlers](/docs/app/api-reference/config/next-config-js/cacheHandlers): Configure custom cache handlers for use cache directives in Next.js.
- [cacheLife](/docs/app/api-reference/config/next-config-js/cacheLife): Learn how to set up cacheLife configurations in Next.js.
- [cacheMaxMemorySize](/docs/app/api-reference/config/next-config-js/cacheMaxMemorySize): Configure the size of the in-memory cache that Next.js keeps in each server instance.
- [compress](/docs/app/api-reference/config/next-config-js/compress): Next.js provides gzip compression to compress rendered content and static files, it only works with the server target. Learn more about it here.
- [crossOrigin](/docs/app/api-reference/config/next-config-js/crossOrigin): Use the \`crossOrigin\` option to add a crossOrigin attribute to the \`script\` tags generated by \`next/script\`.
- [cssChunking](/docs/app/api-reference/config/next-config-js/cssChunking): Use the \`cssChunking\` option to control how CSS files are chunked in your Next.js application.
- [deploymentId](/docs/app/api-reference/config/next-config-js/deploymentId): Configure a deployment identifier used for version skew protection and cache busting.
- [devIndicators](/docs/app/api-reference/config/next-config-js/devIndicators): Configure the position and visibility of the Next.js development indicator with devIndicators.
- [distDir](/docs/app/api-reference/config/next-config-js/distDir): Set a custom build directory to use instead of the default .next directory.
- [enablePrerenderSourceMaps](/docs/app/api-reference/config/next-config-js/enablePrerenderSourceMaps): Enable source maps for errors during prerendering in next build.
- [env](/docs/app/api-reference/config/next-config-js/env): Learn to add and access environment variables in your Next.js application at build time.
- [expireTime](/docs/app/api-reference/config/next-config-js/expireTime): Customize stale-while-revalidate expire time for ISR enabled pages.
- [exportPathMap](/docs/app/api-reference/config/next-config-js/exportPathMap): Customize the pages that will be exported as HTML files when using \`next export\`.
- [exposeTestingApiInProductionBuild](/docs/app/api-reference/config/next-config-js/exposeTestingApiInProductionBuild): Expose the Instant Navigation testing API in production builds for end-to-end tests.
- [generateBuildId](/docs/app/api-reference/config/next-config-js/generateBuildId): Configure the build id, which is used to identify the current build in which your application is being served.
- [generateEtags](/docs/app/api-reference/config/next-config-js/generateEtags): Next.js will generate etags for every page by default. Learn more about how to disable etag generation here.
- [headers](/docs/app/api-reference/config/next-config-js/headers): Add custom HTTP headers to your Next.js app.
- [htmlLimitedBots](/docs/app/api-reference/config/next-config-js/htmlLimitedBots): Specify user agents that require metadata in the initial HTML response.
- [httpAgentOptions](/docs/app/api-reference/config/next-config-js/httpAgentOptions): Next.js will automatically use HTTP Keep-Alive by default. Learn more about how to disable HTTP Keep-Alive here.
- [images](/docs/app/api-reference/config/next-config-js/images): Custom configuration for the next/image loader
- [cacheHandler](/docs/app/api-reference/config/next-config-js/incrementalCacheHandlerPath): Configure the Next.js cache used for storing and revalidating data to use any external service like Redis, Memcached, or others.
- [inlineCss](/docs/app/api-reference/config/next-config-js/inlineCss): Enable inline CSS support.
- [instrumentationClientInject](/docs/app/api-reference/config/next-config-js/instrumentationClientInject): Inject additional client-side instrumentation modules before the user's \`instrumentation-client.\{js,ts}\` file.
- [instrumentationInject](/docs/app/api-reference/config/next-config-js/instrumentationInject): Inject additional server-side instrumentation modules before the project's \`instrumentation.\{js,ts}\` file.
- [logging](/docs/app/api-reference/config/next-config-js/logging): Configure logging behavior in the terminal when running Next.js in development mode, including fetch logging, incoming requests, and forwarding browser console logs to the terminal.
- [mdxRs](/docs/app/api-reference/config/next-config-js/mdxRs): Use the new Rust compiler to compile MDX files in the App Router.
- [onDemandEntries](/docs/app/api-reference/config/next-config-js/onDemandEntries): Configure how Next.js will dispose and keep in memory pages created in development.
- [optimizePackageImports](/docs/app/api-reference/config/next-config-js/optimizePackageImports): API Reference for optimizePackageImports Next.js Config Option
- [output](/docs/app/api-reference/config/next-config-js/output): Next.js automatically traces which files are needed by each page to allow for easy deployment of your application. Learn how it works here.
- [outputHashSalt](/docs/app/api-reference/config/next-config-js/outputHashSalt): Learn how to incorporate a custom salt string into content-addressed output filenames.
- [pageExtensions](/docs/app/api-reference/config/next-config-js/pageExtensions): Extend the default page extensions used by Next.js when resolving pages in the Pages Router.
- [partialPrefetching](/docs/app/api-reference/config/next-config-js/partialPrefetching): Configure the default link prefetch behavior to fetch only the static parts of each route.
- [poweredByHeader](/docs/app/api-reference/config/next-config-js/poweredByHeader): Next.js will add the \`x-powered-by\` header by default. Learn to opt-out of it here.
- [prefetchInlining](/docs/app/api-reference/config/next-config-js/prefetchInlining): Override how the App Router bundles small prefetch responses together.
- [productionBrowserSourceMaps](/docs/app/api-reference/config/next-config-js/productionBrowserSourceMaps): Enables browser source map generation during the production build.
- [proxyClientMaxBodySize](/docs/app/api-reference/config/next-config-js/proxyClientMaxBodySize): Configure the maximum request body size when using proxy.
- [reactCompiler](/docs/app/api-reference/config/next-config-js/reactCompiler): Enable the React Compiler to automatically optimize component rendering.
- [reactMaxHeadersLength](/docs/app/api-reference/config/next-config-js/reactMaxHeadersLength): The maximum length of the headers that are emitted by React and added to the response.
- [reactStrictMode](/docs/app/api-reference/config/next-config-js/reactStrictMode): The complete Next.js runtime is now Strict Mode-compliant, learn how to opt-in
- [redirects](/docs/app/api-reference/config/next-config-js/redirects): Add redirects to your Next.js app.
- [rewrites](/docs/app/api-reference/config/next-config-js/rewrites): Add rewrites to your Next.js app.
- [sassOptions](/docs/app/api-reference/config/next-config-js/sassOptions): Configure Sass options.
- [serverActions](/docs/app/api-reference/config/next-config-js/serverActions): Configure Server Actions behavior in your Next.js application.
- [serverComponentsHmrCache](/docs/app/api-reference/config/next-config-js/serverComponentsHmrCache): Configure whether fetch responses in Server Components are cached across HMR refresh requests.
- [serverExternalPackages](/docs/app/api-reference/config/next-config-js/serverExternalPackages): Opt-out specific dependencies from the Server Components bundling and use native Node.js \`require\`.
- [skipProxyUrlNormalize](/docs/app/api-reference/config/next-config-js/skipProxyUrlNormalize): Let Proxy see the original request instead of Next.js's normalized version. Formerly skipMiddlewareUrlNormalize.
- [skipTrailingSlashRedirect](/docs/app/api-reference/config/next-config-js/skipTrailingSlashRedirect): Disable the automatic trailing slash redirects so you can handle trailing slashes yourself in Proxy.
- [staleTimes](/docs/app/api-reference/config/next-config-js/staleTimes): Learn how to override the invalidation time of the client cache.
- [staticGeneration\*](/docs/app/api-reference/config/next-config-js/staticGeneration): Learn how to configure static generation in your Next.js application.
- [supportsImmutableAssets](/docs/app/api-reference/config/next-config-js/supportsImmutableAssets): Configure support for immutable static assets
- [taint](/docs/app/api-reference/config/next-config-js/taint): Enable tainting Objects and Values.
- [trailingSlash](/docs/app/api-reference/config/next-config-js/trailingSlash): Configure Next.js pages to resolve with or without a trailing slash.
- [transpilePackages](/docs/app/api-reference/config/next-config-js/transpilePackages): Transpile and bundle dependencies from monorepo workspace packages or \`node\_modules\` libraries that ship TypeScript, JSX, or modern syntax.
- [turbopack](/docs/app/api-reference/config/next-config-js/turbopack): Configure Next.js with Turbopack-specific options
- [turbopackChunking](/docs/app/api-reference/config/next-config-js/turbopackChunking): Configure how Turbopack splits your client-side and server-side JavaScript into chunks in production.
- [turbopackFileSystemCache](/docs/app/api-reference/config/next-config-js/turbopackFileSystemCache): Learn how to enable and configure FileSystem Caching for Turbopack builds
- [turbopackGc](/docs/app/api-reference/config/next-config-js/turbopackGc): Configure Turbopack to remove unreachable work from memory and the persistent cache.
- [turbopack.ignoreIssue](/docs/app/api-reference/config/next-config-js/turbopackIgnoreIssue): Suppress specific Turbopack errors and warnings from the CLI output and error overlay.
- [turbopackLazyDynamicImports](/docs/app/api-reference/config/next-config-js/turbopackLazyDynamicImports): Compile client-side dynamic imports when they are first requested during development.
- [turbopackLazyDynamicImportsSSR](/docs/app/api-reference/config/next-config-js/turbopackLazyDynamicImportsSSR): Compile dynamic imports when server rendering first reaches them during development.
- [turbopackLocalPostcssConfig](/docs/app/api-reference/config/next-config-js/turbopackLocalPostcssConfig): Enable per-directory PostCSS config resolution in Turbopack so that the config closest to each CSS file takes precedence over the project root config.
- [turbopackMemoryEviction](/docs/app/api-reference/config/next-config-js/turbopackMemoryEviction): Learn how to control Turbopack's memory eviction strategy for the persistent cache.
- [turbopackPluginRuntimeStrategy](/docs/app/api-reference/config/next-config-js/turbopackPluginRuntimeStrategy): Choose how Turbopack runs Node.js evaluation for webpack loaders, Babel, and PostCSS.
- [turbopackRustReactCompiler](/docs/app/api-reference/config/next-config-js/turbopackRustReactCompiler): Use the native Rust port of the React Compiler with Turbopack instead of the Babel transform.
- [turbopackSeedCacheFromWorktree](/docs/app/api-reference/config/next-config-js/turbopackSeedCacheFromWorktree): Warm-start the Turbopack FileSystem Cache in a new git worktree by seeding it from another checkout of the same repository.
- [typedRoutes](/docs/app/api-reference/config/next-config-js/typedRoutes): Enable support for statically typed links.
- [typescript](/docs/app/api-reference/config/next-config-js/typescript): Configure how Next.js handles TypeScript errors during production builds and specify a custom tsconfig file.
- [urlImports](/docs/app/api-reference/config/next-config-js/urlImports): Configure Next.js to allow importing modules from external URLs.
- [useLightningcss](/docs/app/api-reference/config/next-config-js/useLightningcss): Enable experimental support for Lightning CSS.
- [useOffline](/docs/app/api-reference/config/next-config-js/useOffline): Learn how to enable the experimental \`useOffline\` configuration option to detect connectivity and retry failed requests automatically.
- [useTypeScriptCli](/docs/app/api-reference/config/next-config-js/useTypeScriptCli): Run the project-local TypeScript CLI for type checking during production builds.
- [webVitalsAttribution](/docs/app/api-reference/config/next-config-js/webVitalsAttribution): Learn how to use the webVitalsAttribution option to pinpoint the source of Web Vitals issues.
- [webpack](/docs/app/api-reference/config/next-config-js/webpack): Learn how to customize the webpack config used by Next.js

---

For a semantic overview of all documentation, see [/sitemap.md](/sitemap.md)

For an index of all available documentation, see [/docs/llms.txt](/docs/llms.txt)