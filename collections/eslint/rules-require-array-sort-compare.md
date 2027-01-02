# require-array-sort-compare

> Require `Array#sort` and `Array#toSorted` calls to always provide a `compareFunction`.

This rule requires [type information](https://typescript-eslint.io/getting-started/typed-linting) to run, which comes with performance tradeoffs.

When called without a compare function, `Array#sort()` and `Array#toSorted()` converts all non-undefined array elements into strings and then compares said strings based off their UTF-16 code units \[ [ECMA specification](https://www.ecma-international.org/ecma-262/9.0/#sec-sortcompare)\].

The result is that elements are sorted alphabetically, regardless of their type.
For example, when sorting numbers, this results in a "10 before 2" order:

```ts
[1, 2, 3, 10, 20, 30].sort(); //→ [1, 10, 2, 20, 3, 30]
```

This rule reports on any call to the sort methods that do not provide a `compare` argument.

- Flat Config
- Legacy Config

eslint.config.mjs

```js
export default defineConfig({

  rules: {

    "@typescript-eslint/require-array-sort-compare": "error"

  }

});
```

.eslintrc.cjs

```js
module.exports = {

  "rules": {

    "@typescript-eslint/require-array-sort-compare": "error"

  }

};
```

[Try this rule in the playground ↗](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aRAR1ko9oENo0foVrIA9tDplxAW2KDE6KIiGTI4MAF8QWoA)

## Examples [​](https://typescript-eslint.io/rules/require-array-sort-compare/\#examples "Direct link to Examples")

This rule aims to ensure all calls of the native sort methods provide a `compareFunction`, while ignoring calls to user-defined methods.

- ❌ Incorrect
- ✅ Correct

```ts
const array: any[];

const stringArray: string[];

array.sort()Lint error: Require 'compare' argument. 4:1 - 4:13;

// String arrays should be sorted using `String#localeCompare`.

stringArray.sort();
```

```ts
const array: any[];

const userDefinedType: { sort(): void };

array.sort((a, b) => a - b);

array.sort((a, b) => a.localeCompare(b));

userDefinedType.sort();
```

## Options [​](https://typescript-eslint.io/rules/require-array-sort-compare/\#options "Direct link to Options")

This rule accepts the following options:

```ts
type Options = [

  {

    /** Whether to ignore arrays in which all elements are strings. */

    ignoreStringArrays?: boolean;

  },

];

const defaultOptions: Options = [{ ignoreStringArrays: true }];
```

### `ignoreStringArrays` [​](https://typescript-eslint.io/rules/require-array-sort-compare/\#ignorestringarrays "Direct link to ignorestringarrays")

Whether to ignore arrays in which all elements are strings. Default: `true`.

Examples of code for this rule with `{ ignoreStringArrays: true }`:

- ❌ Incorrect
- ✅ Correct

```ts
const one = 1;

const two = 2;

const three = 3;

[one, two, three].sort()Lint error: Require 'compare' argument. 4:1 - 4:25;
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6aRAR1ko9oENo0foVrIA9tDplxAW2KDE6MAG1w2HIiGTIAGnUasG7JEoBzJpMQBlfFSZmAgkJGoMd2IgPYAvt4C66n4%2BQA&code=MYewdgzgLgBOCmMC8MCMBuAUKSsoHcRkYAmLHaGKACwCd5EUBmLAbQQBorCub74AugDoIIWlAAUASnRA&fileType=.ts)

```ts
const one = '1';

const two = '2';

const three = '3';

[one, two, three].sort();
```

## When Not To Use It [​](https://typescript-eslint.io/rules/require-array-sort-compare/\#when-not-to-use-it "Direct link to When Not To Use It")

If you intentionally want your arrays to be always sorted in a string-like manner, you can turn this rule off safely.

Type checked lint rules are more powerful than traditional lint rules, but also require configuring [type checked linting](https://typescript-eslint.io/getting-started/typed-linting).

See [Troubleshooting > Linting with Type Information > Performance](https://typescript-eslint.io/troubleshooting/typed-linting/performance) if you experience performance degradations after enabling type checked rules.