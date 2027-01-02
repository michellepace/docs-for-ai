# restrict-template-expressions

> Enforce template literal expressions to be of `string` type.

Extending [`"plugin:@typescript-eslint/recommended-type-checked"`](https://typescript-eslint.io/users/configs#recommended-type-checked) in an [ESLint configuration](https://eslint.org/docs/latest/user-guide/configuring/configuration-files#extending-configuration-files) enables this rule.

This rule requires [type information](https://typescript-eslint.io/getting-started/typed-linting) to run, which comes with performance tradeoffs.

JavaScript automatically [converts an object to a string](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String#string_coercion) in a string context, such as when concatenating it with a string using `+` or embedding it in a template literal using `${}`.
The default `toString()` method of objects uses the format `"[object Object]"`, which is often not what was intended.
This rule reports on values used in a template literal string that aren't strings, optionally allowing other data types that provide useful stringification results.

note

The default settings of this rule intentionally do not allow objects with a custom `toString()` method to be used in template literals, because the stringification result may not be user-friendly.

For example, arrays have a custom [`toString()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toString) method, which only calls `join()` internally, which joins the array elements with commas. This means that (1) array elements are not necessarily stringified to useful results (2) the commas don't have spaces after them, making the result not user-friendly. The best way to format arrays is to use [`Intl.ListFormat`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat), which even supports adding the "and" conjunction where necessary.
You must explicitly call `object.toString()` if you want to use this object in a template literal, or turn on the `allowArray` option to specifically allow arrays.
The [`no-base-to-string`](https://typescript-eslint.io/rules/no-base-to-string) rule can be used to guard this case against producing `"[object Object]"` by accident.

- Flat Config
- Legacy Config

eslint.config.mjs

```js
export default defineConfig({

  rules: {

    "@typescript-eslint/restrict-template-expressions": "error"

  }

});
```

.eslintrc.cjs

```js
module.exports = {

  "rules": {

    "@typescript-eslint/restrict-template-expressions": "error"

  }

};
```

[Try this rule in the playground ↗](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMkRNGhzokcGAC%2BIHUA)

## Examples [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#examples "Direct link to Examples")

- ❌ Incorrect
- ✅ Correct

```ts
const arg1 = [1, 2];

const msg1 = `arg1 = ${arg1Lint error: Invalid type "number[]" of template literal expression. 2:24 - 2:28}`;

const arg2 = { name: 'Foo' };

const msg2 = `arg2 = ${arg2 || nullLint error: Invalid type "{ name: string; }" of template literal expression. 5:24 - 5:36}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMkRNGhzokcGAC%2BIHUA&code=MYewdgzgLgBAhgJwOYEYYF4YG0UBoYBMAugNwBQoksAthKhjAAaL2YAkA3iygL6PkVw0eMgIMOMMHGoBTAFwwA5ADEQIRTB7lKw2kjGZmohpxZiAPuckBXADa2%2BJIA&fileType=.ts)

```ts
const arg = 'foo';

const msg1 = `arg = ${arg}`;

const msg2 = `arg = ${arg || 'default'}`;

const stringWithKindProp: string & { _kind?: 'MyString' } = 'foo';

const msg3 = `stringWithKindProp = ${stringWithKindProp}`;
```

## Options [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#options "Direct link to Options")

This rule accepts the following options, and has more strict settings in the [strict](https://typescript-eslint.io/users/configs#strict) and [strict-type-checked](https://typescript-eslint.io/users/configs#strict-type-checked) configs.

```ts
type Options = [

  {

    /** Types to allow in template expressions. */

    allow?: (

      | {

          from: 'file';

          includeDerived?: boolean;

          name: string | string[];

          path?: string;

        }

      | {

          from: 'lib';

          includeDerived?: boolean;

          name: string | string[];

        }

      | {

          from: 'package';

          includeDerived?: boolean;

          name: string | string[];

          package: string;

        }

      | string

    )[];

    /** Whether to allow `any` typed values in template expressions. */

    allowAny?: boolean;

    /** Whether to allow `array` typed values in template expressions. */

    allowArray?: boolean;

    /** Whether to allow `boolean` typed values in template expressions. */

    allowBoolean?: boolean;

    /** Whether to allow `never` typed values in template expressions. */

    allowNever?: boolean;

    /** Whether to allow `nullish` typed values in template expressions. */

    allowNullish?: boolean;

    /** Whether to allow `number` typed values in template expressions. */

    allowNumber?: boolean;

    /** Whether to allow `regexp` typed values in template expressions. */

    allowRegExp?: boolean;

  },

];

const defaultOptionsRecommended: Options = [

  {

    allow: [{ name: ['Error', 'URL', 'URLSearchParams'], from: 'lib' }],

    allowAny: true,

    allowBoolean: true,

    allowNullish: true,

    allowNumber: true,

    allowRegExp: true,

  },

];

// These options are merged on top of the recommended defaults

const defaultOptionsStrict: Options = [

  {

    allowAny: false,

    allowBoolean: false,

    allowNever: false,

    allowNullish: false,

    allowNumber: false,

    allowRegExp: false,

  },

];
```

### `allowNumber` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allownumber "Direct link to allownumber")

Whether to allow `number` typed values in template expressions. Default: `true`.

Examples of additional **correct** code for this rule with `{ allowNumber: true }`:

```ts
const arg = 123;

const msg1 = `arg = ${arg}`;

const msg2 = `arg = ${arg || 'zero'}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4A5WPwBGm9GC6xEh7AF9PAXTU%2BXkA&code=MYewdgzgLgBAhgJwOYwLwwIwCYDMBuAKFElgFsIkM0YADRFdAEgG96BfGw46GcpLanWTUW9GAB9xMAOQAvAKYIQ0jniA&fileType=.ts)

This option controls both numbers and BigInts.

We recommend avoiding using this option if you use any floating point numbers.
Although `` `${1}` `` evaluates to `'1'`, `` `${0.1 + 0.2}` `` evaluates to `'0.30000000000000004'`.
Consider using [`.toFixed()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toFixed) or [`.toPrecision()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toPrecision) instead.

### `allowBoolean` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allowboolean "Direct link to allowboolean")

Whether to allow `boolean` typed values in template expressions. Default: `true`.

Examples of additional **correct** code for this rule with `{ allowBoolean: true }`:

```ts
const arg = true;

const msg1 = `arg = ${arg}`;

const msg2 = `arg = ${arg || 'not truthy'}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4AhOXKTCm6MF1iJD2AL6eAump8vIA&code=MYewdgzgLgBAhgJwOYwLwyggrgUwNwBQoksAthEgIxowAGiK6AJAN4MC%2Bthx0M5SAJhr1kNVgxgAfSTADkYELExYoACwCeszniA&fileType=.ts)

### `allowAny` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allowany "Direct link to allowany")

Whether to allow `any` typed values in template expressions. Default: `true`.

Examples of additional **correct** code for this rule with `{ allowAny: true }`:

```ts
const user = JSON.parse('{ "name": "foo" }');

const msg1 = `arg = ${user.name}`;

const msg2 = `arg = ${user.name || 'the user with no name'}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4BBJoXRgusRIewBfNwF01n90A&code=MYewdgzgLgBArhApgJxgXhgKQMoHkByAdAA4CGySAFAOQDeMARGKQLaIMBcjAZiCAzAC%2B1AJQBuAFChIsFhADmARnQwABuXkqAJLQQpCzNoNWTp0GHPkAmFeuSaMOvcgOtEMAD4eY1KAAt3ZxgAdwBLfxgwEEi3amMxIA&fileType=.ts)

### `allowNullish` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allownullish "Direct link to allownullish")

Whether to allow `nullish` typed values in template expressions. Default: `true`.

Examples of additional **correct** code for this rule with `{ allowNullish: true }`:

```ts
const arg = condition ? 'ok' : null;

const msg1 = `arg = ${arg}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4A5BI2QALdGC6xEh7AF9PAXTU%2BXkA&code=MYewdgzgLgBAhgJwOYwLw1GAJgSyj8GAfhgHIQBrUmALhjAFcAbJgbgChNoYBbCJAIxoYAA0Qp0AEgDe4gL4jWQA&fileType=.ts)

### `allowRegExp` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allowregexp "Direct link to allowregexp")

Whether to allow `regexp` typed values in template expressions. Default: `true`.

Examples of additional **correct** code for this rule with `{ allowRegExp: true }`:

```ts
const arg = new RegExp('foo');

const msg1 = `arg = ${arg}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4AlRAHMAopPRgusRIewBfLwF01X28gA&code=MYewdgzgLgBAhgJwOYwLwzAUwO4wEqZICiAHgA4AUA5AGYghUCUA3AFCiSwC2ESAjGhgADRCnQASAN6iAvkOZA&fileType=.ts)

```ts
const arg = /foo/;

const msg1 = `arg = ${arg}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4AlRAHMAopPRgusRIewBfLwF01X28gA&code=MYewdgzgLgBAhgJwOYwLwwPQDMQgwbgChRJYBbCJARjRgANEV0ASAb0YF878g&fileType=.ts)

### `allowNever` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allownever "Direct link to allownever")

Whether to allow `never` typed values in template expressions. Default: `false`.

Examples of additional **correct** code for this rule with `{ allowNever: true }`:

```ts
const arg = 'something';

const msg1 = typeof arg === 'string' ? arg : `arg = ${arg}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4A5RADdN6MF1iJD2AL4eAumu%2BeQA&code=MYewdgzgLgBAhgJwOYwLwwOQRAWwKZQAWAlmEhgNwBQoksOESAjGjFAJ4AOeIAZvMjSp0WKAlLkYAfgEoAXDAAGiFOgAkAbxUBfRRSA&fileType=.ts)

### `allowArray` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allowarray "Direct link to allowarray")

Whether to allow `array` typed values in template expressions. Default: `false`.

This option recursively checks the type of each array element, so an error is reported if any element has an unacceptable type.

Examples of additional **correct** code for this rule with `{ allowArray: true }`:

```ts
const arg = ['foo', 'bar'];

const msg1 = `arg = ${arg}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMAbXDYciaNDnRIAGjXqs67JGHx4cgO4BBLcMLowXWIkPYAvu4C6arx6A&code=MYewdgzgLgBAhgJwOYwLwwNoHIBmIRYA0MWARolgLoDcAUKJLALYRICMaMABoiugCQBvXgF8u1IA&fileType=.ts)

### `allow` [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#allow "Direct link to allow")

Types to allow in template expressions. Default: `[{ "name": [ "Error", "URL", "URLSearchParams" ], "from": "lib" }]`.

This option takes the shared [`TypeOrValueSpecifier` format](https://typescript-eslint.io/packages/type-utils/type-or-value-specifier).

Examples of additional **correct** code for this rule with the default option `{ allow: [{ from: 'lib', name: 'Error' }, { from: 'lib', name: 'URL' }, { from: 'lib', name: 'URLSearchParams' }] }`:

```ts
const error = new Error();

const msg1 = `arg = ${error}`;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aFfKsu-RAW2LwAhn3oAPYh2TJKAeyaoMkRNGhzokcGAC%2BIHUA&code=MYewdgzgLgBApgJwSBMC8MxwO4wKJIoAUAlANwBQoksAthAOYCM6MABgIYIOsAkA3omQIAvmzJA&fileType=.ts)

## When Not To Use It [​](https://typescript-eslint.io/rules/restrict-template-expressions/\#when-not-to-use-it "Direct link to When Not To Use It")

If you're not worried about incorrectly stringifying non-string values in template literals, then you likely don't need this rule.

Type checked lint rules are more powerful than traditional lint rules, but also require configuring [type checked linting](https://typescript-eslint.io/getting-started/typed-linting).

See [Troubleshooting > Linting with Type Information > Performance](https://typescript-eslint.io/troubleshooting/typed-linting/performance) if you experience performance degradations after enabling type checked rules.