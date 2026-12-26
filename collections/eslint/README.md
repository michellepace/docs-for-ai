# Curated docs for: eslint

**What are ESLint and typescript-eslint?** ESLint is a pluggable JavaScript linter: it runs configurable rules over your code to flag bugs and risky patterns, and autofixes many of them. typescript-eslint lets ESLint lint TypeScript. It provides the parser, TypeScript-aware rules and shared configs, and some of those rules use the type checker for deeper checks.

**What was curated?** Docs for checking whether the flat-config ESLint setup in a Next.js + React + TypeScript project follows best practice: the configuration guides, CLI, debugging, typed linting, presets, Prettier interop and FAQs, plus the Next.js and React Hooks plugin overviews. Rule pages cover only the rules my own config sets directly, plus both rules overviews. Extending ESLint (custom rules and plugins), the Node.js API, legacy eslintrc setup and contributor docs were left out.

**Curation Index:** [`INDEX.xml`](INDEX.xml)

**Curation Sources:**
- ESLint: https://github.com/eslint/eslint/tree/main/docs/src (rules overview from https://eslint.org/docs/latest/rules)
- typescript-eslint: https://github.com/typescript-eslint/typescript-eslint/tree/main/docs (rule pages from https://typescript-eslint.io/rules)
- Next.js: https://nextjs.org/docs/app/api-reference/config/eslint (one page)
- React: https://react.dev/reference/eslint-plugin-react-hooks (one page; its lint rule pages are in [`react/`](../react/))
- Prettier: https://github.com/prettier/eslint-config-prettier/blob/main/README.md (one page)
