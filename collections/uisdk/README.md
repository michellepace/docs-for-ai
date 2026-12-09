# UI SDK Documentation

Curated docs for targeted AI context.

- Curation Index: [INDEX.xml](INDEX.xml)
- Curation Source: https://ui-sdk.dev/docs

**What is UI SDK?** A TypeScript library from Vercel that gives you and your agents tested accessibility and interaction logic, so you can build custom components that work properly with keyboards and screen readers. You define a component's behavior once as a primitive, render it in React, Vue, Svelte, Solid or Web Components, and style its unstyled parts however you like.

## Why Use It

- **Your in-app agent uses the UI through component APIs, not screenshots.** Connect a model to the bridge (`createAgent`) and it calls actions like `setValue` instead of reading the page and clicking. In Vercel's own benchmark, an agent finished a task in 2 tool calls instead of 17, at 85% less cost.
- **The user's browser agent can use your app too, without you building an agent.** Call `registerTools` once and the agent built into the user's browser can read and operate your components through WebMCP. This works only in browsers that support it.
- **Coding agents build the component you need, not just a stock one.** Behaviours such as focus, selection, popups and drag and drop come with keyboard and ARIA support already tested, so an agent can build a kanban board or a line-item editor without writing that logic itself.
- **People stay in control.** `allow`, `data-agent-confirm`, `data-agent-secret` and `data-agent-hidden` decide what an agent may change or see. Change callbacks receive `source: "agent"`, so the app can cancel an agent's change.
- **It sits below shadcn/ui, not instead of it.** UI SDK is a headless behaviour layer, comparable to Radix or Base UI. shadcn/ui is a styled kit one level up. Vercel hasn't said whether shadcn/ui will be rebuilt on it.

Sources: [ui-sdk.dev/docs/agents](https://ui-sdk.dev/docs/agents), [InfoQ](https://www.infoq.com/news/2026/11/vercel-ui-sdk/), [DEV](https://dev.to/dishant0406/vercels-ui-sdk-hands-agents-behaviors-not-components-25n0)
