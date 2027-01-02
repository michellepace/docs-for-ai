# switch-exhaustiveness-check

> Require switch-case statements to be exhaustive.

Some problems reported by this rule are manually fixable by editor [suggestions](https://eslint.org/docs/latest/developer-guide/working-with-rules#providing-suggestions).

This rule requires [type information](https://typescript-eslint.io/getting-started/typed-linting) to run, which comes with performance tradeoffs.

When working with union types or enums in TypeScript, it's common to want to write a `switch` statement intended to contain a `case` for each possible type in the union or the enum.
However, if the union type or the enum changes, it's easy to forget to modify the cases to account for any new types.

This rule reports when a `switch` statement over a value typed as a union of literals or as an enum is missing a case for any of those literal types and does not have a `default` clause.

- Flat Config
- Legacy Config

eslint.config.mjs

```js
export default defineConfig({

  rules: {

    "@typescript-eslint/switch-exhaustiveness-check": "error"

  }

});
```

.eslintrc.cjs

```js
module.exports = {

  "rules": {

    "@typescript-eslint/switch-exhaustiveness-check": "error"

  }

};
```

[Try this rule in the playground ↗](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6ZAd0vzIAt6AHrwCGsZPkoA3RExTJafRGQDW6KImjQA9tEjgwAXxAGgA)

## Options [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#options "Direct link to Options")

This rule accepts the following options:

```ts
type Options = [

  {

    /** If 'true', allow 'default' cases on switch statements with exhaustive cases. */

    allowDefaultCaseForExhaustiveSwitch?: boolean;

    /** If 'true', the 'default' clause is used to determine whether the switch statement is exhaustive for union type */

    considerDefaultExhaustiveForUnions?: boolean;

    /** Regular expression for a comment that can indicate an intentionally omitted default case. */

    defaultCaseCommentPattern?: string;

    /** If 'true', require a 'default' clause for switches on non-union types. */

    requireDefaultForNonUnion?: boolean;

  },

];

const defaultOptions: Options = [

  {

    allowDefaultCaseForExhaustiveSwitch: true,

    considerDefaultExhaustiveForUnions: false,

    requireDefaultForNonUnion: false,

  },

];
```

### `allowDefaultCaseForExhaustiveSwitch` [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#allowdefaultcaseforexhaustiveswitch "Direct link to allowdefaultcaseforexhaustiveswitch")

If 'true', allow 'default' cases on switch statements with exhaustive cases. Default: `true`.

If set to false, this rule will also report when a `switch` statement has a case for everything in a union and _also_ contains a `default` case. Thus, by setting this option to false, the rule becomes stricter.

When a `switch` statement over a union type is exhaustive, a final `default` case would be a form of dead code.
Additionally, if a new value is added to the union type and you're using [`considerDefaultExhaustiveForUnions`](https://typescript-eslint.io/rules/switch-exhaustiveness-check/#considerDefaultExhaustiveForUnions), a `default` would prevent the `switch-exhaustiveness-check` rule from reporting on the new case not being handled in the `switch` statement.

#### `allowDefaultCaseForExhaustiveSwitch` Caveats [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#allowdefaultcaseforexhaustiveswitch-caveats "Direct link to allowdefaultcaseforexhaustiveswitch-caveats")

It can sometimes be useful to include a redundant `default` case on an exhaustive `switch` statement if it's possible for values to have types not represented by the union type.
For example, in applications that can have version mismatches between clients and servers, it's possible for a server running a newer software version to send a value not recognized by the client's older typings.

If your project has a small number of intentionally redundant `default` cases, you might want to use an [inline ESLint disable comment](https://eslint.org/docs/latest/use/configure/rules#use-configuration-comments) for each of them.

If your project has many intentionally redundant `default` cases, you may want to disable `allowDefaultCaseForExhaustiveSwitch` and use the [`default-case` core ESLint rule](https://eslint.org/docs/latest/rules/default-case) along with [a `satisfies never` check](https://www.typescriptlang.org/play?#code/C4TwDgpgBAYgTgVwJbCgXigcgIZjAGwkygB8sAjbAO2u0wG4AoRgMwSoGNgkB7KqBAGcI8ZMAAULRCgBcsacACUcwcDhIqAcygBvRlCiCA7ig4ALKJIWLd+g1A7ZhWXASJy99+3AjAEcfhw8QgApZA4iJi8AX2YvR2dMShoaTA87Lx8-AIpaGjCkCIYMqFiSgBMIFmwEfGB0rwMpMUNsbkEWJAhBKCoIADcIOCjGrP9A9gBrKh4jKgKikYNY5cZYoA).

### `requireDefaultForNonUnion` [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#requiredefaultfornonunion "Direct link to requiredefaultfornonunion")

If 'true', require a 'default' clause for switches on non-union types. Default: `false`.

If set to true, this rule will also report when a `switch` statement switches over a non-union type (like a `number` or `string`, for example) and that `switch` statement does not have a `default` case. Thus, by setting this option to true, the rule becomes stricter.

This is generally desirable so that `number` and `string` switches will be subject to the same exhaustive checks that your other switches are.

Examples of additional **incorrect** code for this rule with `{ requireDefaultForNonUnion: true }`:

```ts
const value: number = Math.floor(Math.random() * 3);

switch (value) {

  case 0:

    return 0;

  case 1:

    return 1;

}
```

Since `value` is a non-union type it requires the switch case to have a default clause only with `requireDefaultForNonUnion` enabled.

### `considerDefaultExhaustiveForUnions` [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#considerdefaultexhaustiveforunions "Direct link to considerdefaultexhaustiveforunions")

If 'true', the 'default' clause is used to determine whether the switch statement is exhaustive for union type Default: `false`.

If set to true, a `switch` statement over a union type that includes a `default` case is considered exhaustive.
Otherwise, the rule enforces explicitly handling every constituent of the union type with their own explicit `case`.
Keeping this option disabled can be useful if you want to make sure every value added to the union receives explicit handling, with the `default` case reserved for reporting an error.

Examples of additional **correct** code with `{ considerDefaultExhaustiveForUnions: true }`:

```ts
declare const literal: 'a' | 'b';

switch (literal) {

  case 'a':

    break;

  default:

    break;

}
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6ZAd0vzIAt6AHrwCGsZPkoA3RExTJafRGQDW6MAG1w2HImjQA9tEgAaLdqzbskMvqbJKAE10ARRADNR8fAFEho8VKIAGKGAKpMlLaoGPhwiGbYAL4JALpayYlAA&code=CYUwxgNghgTiAEYD2A7AzgF3hAlhkMUEAXPAORRnwA%2B5ARmQNwBQzaA7nmABbwAUufIQgBKeAG9m8RFDQIKZYlOnw6cKAGsW00ADMoAVwgYlK1eq3MAvkA&fileType=.ts)

### `defaultCaseCommentPattern` [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#defaultcasecommentpattern "Direct link to defaultcasecommentpattern")

Regular expression for a comment that can indicate an intentionally omitted default case.

Default: `/^no default$/iu`.

It can sometimes be preferable to omit the default case for only some switch statements.
For those situations, this rule can be given a pattern for a comment that's allowed to take the place of a `default:`.

Examples of additional **correct** code with `{ defaultCaseCommentPattern: "^skip\\sdefault" }`:

```ts
declare const value: 'a' | 'b';

switch (value) {

  case 'a':

    break;

  // skip default

}
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6ZAd0vzIAt6AHrwCGsZPkoA3RExTJafRGQDW6MAG1w2HImjQA9tEgAaLdqzbskACaIAZqPj4AwsOSJn%2BgLZeZ%2BAArC%2BPi6TGqQAHrIytRgtg4I%2BJBm2AC%2BKQC6WumpQA&code=CYUwxgNghgTiAEYD2A7AzgF3gNyhAriAFzwDkUp8APmQEakDcAUE2gO4CWGYAFvABS4CIAJTwA3k3iIoaBOVJEp0%2BLThQA1s2kB6HfDQaOAB3igAZlHwQMTAL5A&fileType=.ts)

## Examples [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#examples "Direct link to Examples")

When the switch doesn't have exhaustive cases, either filling them all out or adding a default (if you have `considerDefaultExhaustiveForUnions` enabled) will address the rule's complaint.

Here are some examples of code working with a union of literals:

- ❌ Incorrect
- ✅ Correct (Exhaustive)
- ✅ Correct (Defaulted)

```ts
type Day =

  | 'Monday'

  | 'Tuesday'

  | 'Wednesday'

  | 'Thursday'

  | 'Friday'

  | 'Saturday'

  | 'Sunday';

declare const day: Day;

let result = 0;

switch (dayLint error: Switch is not exhaustive. Cases not matched: "Friday" | "Saturday" | "Sunday" | "Thursday" | "Tuesday" | "Wednesday" 13:9 - 13:12) {

  case 'Monday':

    result = 1;

    break;

}
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6ZAd0vzIAt6AHrwCGsZPkoA3RExTJafRGQDW6KImjQA9tEjgwAXxAGgA&code=C4TwDgpgBAIghiKBeAUFKAfKByAsgewDsATBbNTHAFQFcIBnUkc9LbAdQmMIaZcuxUAFjQBOjMhTYAxUQEs%2BUnAGU4wMYtYqaJMgG4UKYhADGAGzijoJovWBQmALlgIDZiPav0aZ%2B0igADAYo9ADucsAmQlAAFEwAlFAA3hQmcPTQeER8jhToXj5%2BUACMBujoAEZWcADWBgC%2BQA&fileType=.ts)

```ts
type Day =

  | 'Monday'

  | 'Tuesday'

  | 'Wednesday'

  | 'Thursday'

  | 'Friday'

  | 'Saturday'

  | 'Sunday';

declare const day: Day;

let result = 0;

switch (day) {

  case 'Monday':

    result = 1;

    break;

  case 'Tuesday':

    result = 2;

    break;

  case 'Wednesday':

    result = 3;

    break;

  case 'Thursday':

    result = 4;

    break;

  case 'Friday':

    result = 5;

    break;

  case 'Saturday':

    result = 6;

    break;

  case 'Sunday':

    result = 7;

    break;

}
```

```ts
// requires `considerDefaultExhaustiveForUnions` to be set to true

type Day =

  | 'Monday'

  | 'Tuesday'

  | 'Wednesday'

  | 'Thursday'

  | 'Friday'

  | 'Saturday'

  | 'Sunday';

declare const day: Day;

let result = 0;

switch (day) {

  case 'Monday':

    result = 1;

    break;

  default:

    result = 42;

}
```

Likewise, here are some examples of code working with an enum:

- ❌ Incorrect
- ✅ Correct (Exhaustive)
- ✅ Correct (Defaulted)

```ts
enum Fruit {

  Apple,

  Banana,

  Cherry,

}

declare const fruit: Fruit;

switch (fruitLint error: Switch is not exhaustive. Cases not matched: Fruit.Banana | Fruit.Cherry 9:9 - 9:14) {

  case Fruit.Apple:

    console.log('an apple');

    break;

}
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6ZAd0vzIAt6AHrwCGsZPkoA3RExTJafRGQDW6KImjQA9tEjgwAXxAGgA&code=KYOwrgtgBAYgTmAlgFygbwFBSgQQA54A2wANFlAEICGINVZ2AwgBbBxwCeZAvhhgCbAAxoSpxgUIQHsQAZ1QAzBCgBcsZcgDcfWQHcUQ5lAAUSpMgCU6ckKqyJ8cwDp8RYCvLZpcqcSeEpAHNjAHIaKCoCYhCLbWxsACNxKgBrbW4gA&fileType=.ts)

```ts
enum Fruit {

  Apple,

  Banana,

  Cherry,

}

declare const fruit: Fruit;

switch (fruit) {

  case Fruit.Apple:

    console.log('an apple');

    break;

  case Fruit.Banana:

    console.log('a banana');

    break;

  case Fruit.Cherry:

    console.log('a cherry');

    break;

}
```

```ts
// requires `considerDefaultExhaustiveForUnions` to be set to true

enum Fruit {

  Apple,

  Banana,

  Cherry,

}

declare const fruit: Fruit;

switch (fruit) {

  case Fruit.Apple:

    console.log('an apple');

    break;

  default:

    console.log('a fruit');

    break;

}
```

## When Not To Use It [​](https://typescript-eslint.io/rules/switch-exhaustiveness-check/\#when-not-to-use-it "Direct link to When Not To Use It")

If you don't frequently `switch` over union types or enums with many parts, or intentionally wish to leave out some parts, this rule may not be for you.

Type checked lint rules are more powerful than traditional lint rules, but also require configuring [type checked linting](https://typescript-eslint.io/getting-started/typed-linting).

See [Troubleshooting > Linting with Type Information > Performance](https://typescript-eslint.io/troubleshooting/typed-linting/performance) if you experience performance degradations after enabling type checked rules.