# consistent-type-imports

> Enforce consistent usage of type imports.

🔧

Some problems reported by this rule are automatically fixable by the [`--fix` ESLint command line option](https://eslint.org/docs/latest/user-guide/command-line-interface#--fix).

TypeScript allows specifying a `type` keyword on imports to indicate that the export exists only in the type system, not at runtime.
This allows transpilers to drop imports without knowing the types of the dependencies.

> See [Blog > Consistent Type Exports and Imports: Why and How](https://typescript-eslint.io/blog/consistent-type-imports-and-exports-why-and-how) for more details.

- Flat Config
- Legacy Config

eslint.config.mjs

```js
export default defineConfig({

  rules: {

    "@typescript-eslint/consistent-type-imports": "error"

  }

});
```

.eslintrc.cjs

```js
module.exports = {

  "rules": {

    "@typescript-eslint/consistent-type-imports": "error"

  }

};
```

[Try this rule in the playground ↗](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMkRNGhTI4MAF8QaoA)

## Options

This rule accepts the following options:

```ts
type Options = [

  {

    /** Whether to disallow type imports in type annotations (`import()`). */

    disallowTypeAnnotations?: boolean;

    /** The expected type modifier to be added when an import is detected as used only in the type position. */

    fixStyle?:

      | 'inline-type-imports'

      /** The expected type modifier to be added when an import is detected as used only in the type position. */

      | 'separate-type-imports';

    /** The expected import kind for type-only imports. */

    prefer?:

      | 'no-type-imports'

      /** The expected import kind for type-only imports. */

      | 'type-imports';

  },

];

const defaultOptions: Options = [

  {

    disallowTypeAnnotations: true,

    fixStyle: 'separate-type-imports',

    prefer: 'type-imports',

  },

];
```

### `prefer`

The expected import kind for type-only imports. Default: `"type-imports"`.

Valid values for `prefer` are:

- `type-imports` will enforce that you always use `import type Foo from '...'` except referenced by metadata of decorators. It is the default.
- `no-type-imports` will enforce that you always use `import Foo from '...'`.

Examples of **correct** code with `{prefer: 'type-imports'}`, and **incorrect** code with `{prefer: 'no-type-imports'}`.

```ts
import type { Foo } from 'Foo';

import type Bar from 'Bar';

type T = Foo;

const x: Bar = 1;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMAbXDYciaNCmQANIqVYl2SMWiIAZivRRhiURKkzI27AF8HAXUXPHQA&code=JYWwDg9gTgLgBDAnmApnA3nAYhCcC%2BcAZlBCHAOQ4QUDcAUKJLAsmgEICGUxp5FXKHXpJUcACpwAvNlwMAxhAB2AZ3gAPAFxxB0uAEZaQA&fileType=.ts)

Examples of **incorrect** code with `{prefer: 'type-imports'}`, and **correct** code with `{prefer: 'no-type-imports'}`.

```ts
import { Foo } from 'Foo';

import Bar from 'Bar';

type T = Foo;

const x: Bar = 1;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMAbXDYciaNCmQANIqVYl2SMWiIAZivRRhiURKkzI27AF8HAXUXPHQA&code=JYWwDg9gTgLgBAbzgMQhOBfOAzKERwDkqEhA3AFCiSxwBCAhlDngYY1ORTAJ5gCmcACpwAvCjSUAxhAB2AZ3gAPAFz0mYuAEYyQA&fileType=.ts)

### `fixStyle`

The expected type modifier to be added when an import is detected as used only in the type position. Default: `"separate-type-imports"`.

Valid values for `fixStyle` are:

- `separate-type-imports` will add the type keyword after the import keyword `import type { A } from '...'`. It is the default.
- `inline-type-imports` will inline the type keyword `import { type A } from '...'` and is only available in TypeScript 4.5 and onwards. See [documentation here](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-5.html#type-modifiers-on-import-names "TypeScript 4.5 documentation on type modifiers and import names").

- ❌ Incorrect
- ✅ With \`separate-type-imports\`
- ✅ With \`inline-type-imports\`

```ts
import { Foo } from 'Foo';

import Bar from 'Bar';

type T = Foo;

const x: Bar = 1;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMkRNGhTI4MAF8QaoA&code=JYWwDg9gTgLgBAbzgMQhOBfOAzKERwDkqEhA3AFCiSxwBCAhlDngYY1ORTAJ5gCmcACpwAvCjSUAxhAB2AZ3gAPAFz0mYuAEYyQA&fileType=.ts)

```ts
import type { Foo } from 'Foo';

import type Bar from 'Bar';

type T = Foo;

const x: Bar = 1;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMAbXDYciaNCmQANIqVYl2SADNKADwDKRJOijJExAIbQ7-ISUSiJUmZG3YAvj4BdRX9fIA&code=JYWwDg9gTgLgBDAnmApnA3nAYhCcC%2BcAZlBCHAOQ4QUDcAUKJLAsmgEICGUxp5FXKHXpJUcACpwAvNlwMAxhAB2AZ3gAPAFxxB0uAEZaQA&fileType=.ts)

```ts
import { type Foo } from 'Foo';

import type Bar from 'Bar';

type T = Foo;

const x: Bar = 1;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMAbXDYciaNCmQANIqVYl2SADNKADwDKRJOijNGTREJL3xk6am3YAvu4C6irx6A&code=JYWwDg9gTgLgBAbzjAnmApnAYhCcC%2BcAZlBCHAOQ4QUDcAUKJLMmpgEICGUxp5FXKHXqoMcACpwAvNlwMAxhAB2AZ3gAPAFxxB0uAEZaQA&fileType=.ts)

### `disallowTypeAnnotations`

Whether to disallow type imports in type annotations (`import()`). Default: `true`.

Examples of **incorrect** code with `{disallowTypeAnnotations: true}`:

```ts
type T = import('Foo').Foo;

const x: import('Bar') = 1;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6MgeyeUuX0Ra0ipWpQC2xDtHyoMAbXDYciaNCmQANIqVYl2SABNeAQ3jwOAdwAqJRAEEmTDvmP5KXWWHxxE27AF8-AF1FQP8gA&code=C4TwDgpgBAKlC8UCWBbMB7ATsAFAcgDF108BKAOiPQG4AoAY3QDsBnYKADwC5k0tc8AIQCGmMgigBGakA&fileType=.ts)

## Caveat: `@decorators` \+ `experimentalDecorators: true` \+ `emitDecoratorMetadata: true`

note

If you are using `experimentalDecorators: false` (eg [TypeScript v5.0's stable decorators](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html#decorators)) then the rule will always report errors as expected.
This caveat **only** applies to `experimentalDecorators: true`

The rule will **_not_** report any errors in files _that contain decorators_ when **both**`experimentalDecorators` and `emitDecoratorMetadata` are turned on.

> See [Blog > Changes to consistent-type-imports when used with legacy decorators and decorator metadata](https://typescript-eslint.io/blog/changes-to-consistent-type-imports-with-decorators) for more details.

If you are using [type-aware linting](https://typescript-eslint.io/getting-started/typed-linting) then we will automatically infer your setup from your tsconfig and you should not need to configure anything.
Otherwise you can explicitly tell our tooling to analyze your code as if the compiler option was turned on by setting both [`parserOptions.emitDecoratorMetadata = true`](https://typescript-eslint.io/packages/parser/#emitdecoratormetadata) and [`parserOptions.experimentalDecorators = true`](https://typescript-eslint.io/packages/parser/#experimentaldecorators).

## Comparison with `importsNotUsedAsValues` / `verbatimModuleSyntax`

[`verbatimModuleSyntax`](https://www.typescriptlang.org/tsconfig#verbatimModuleSyntax) was introduced in TypeScript v5.0 (as a replacement for `importsNotUsedAsValues`).
This rule and `verbatimModuleSyntax` overlap in some situations, but there are a few behavior differences:

| Situation | `consistent-type-imports` (ESLint) | `verbatimModuleSyntax` (TypeScript) |
| --- | --- | --- |
| Unused imports | Ignored (consider using [`@typescript-eslint/no-unused-vars`](https://typescript-eslint.io/rules/no-unused-vars)) | Type error |
| Usage with `emitDecoratorMetadata` & `experimentalDecorators` | Ignores files that contain decorators | Reports on files that contain decorators |
| Failures detected | Does not fail `tsc` build; can be auto-fixed with `--fix` | Fails `tsc` build; cannot be auto-fixed on the command-line |
| `import { type T } from 'T';` | TypeScript will emit nothing (it "elides" the import) | TypeScript emits `import {} from 'T'` |

Because they have slightly different goals, using both this rule and `verbatimModuleSyntax` at the same time can lead to conflicting and/or duplicate reports on the same import.
For example, TypeScript may report that a type must be imported using `import type`, and this rule may also report that the import should use your configured style.
If you want ESLint autofixes and style enforcement for explicit `import type`, keep this rule enabled.
If TypeScript's diagnostics are sufficient for your project, you can disable this rule to avoid duplicate reports.

## When Not To Use It

If you specifically want to use both import kinds for stylistic reasons, or don't wish to enforce one style over the other, you can avoid this rule.

However, keep in mind that inconsistent style can harm readability in a project.
We recommend picking a single option for this rule that works best for your project.

## Related To

- [`no-import-type-side-effects`](https://typescript-eslint.io/rules/no-import-type-side-effects)
- [`import/consistent-type-specifier-style`](https://github.com/import-js/eslint-plugin-import/blob/main/docs/rules/consistent-type-specifier-style.md)
- [`import/no-duplicates` with `{"prefer-inline": true}`](https://github.com/import-js/eslint-plugin-import/blob/main/docs/rules/no-duplicates.md#inline-type-imports)

## Resources

- [Rule source](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/src/rules/consistent-type-imports.ts)
- [Test source](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/tests/rules/consistent-type-imports.test.ts)