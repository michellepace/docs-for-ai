# no-confusing-void-expression

> Require expressions of type void to appear in statement position.

🔒

Extending [`"plugin:@typescript-eslint/strict-type-checked"`](https://typescript-eslint.io/users/configs#strict-type-checked) in an [ESLint configuration](https://eslint.org/docs/latest/user-guide/configuring/configuration-files#extending-configuration-files) enables this rule.

🔧

Some problems reported by this rule are automatically fixable by the [`--fix` ESLint command line option](https://eslint.org/docs/latest/user-guide/command-line-interface#--fix).

💡

Some problems reported by this rule are manually fixable by editor [suggestions](https://eslint.org/docs/latest/developer-guide/working-with-rules#providing-suggestions).

💭

This rule requires [type information](https://typescript-eslint.io/getting-started/typed-linting) to run, which comes with performance tradeoffs.

`void` in TypeScript refers to a function return that is meant to be ignored.
Attempting to use a `void`-typed value, such as storing the result of a called function in a variable, is often a sign of a programmer error.
`void` can also be misleading for other developers even if used correctly.

This rule prevents `void` type expressions from being used in misleading locations such as being assigned to a variable, provided as a function argument, or returned from a function.

- Flat Config
- Legacy Config

eslint.config.mjs

```js
export default defineConfig({

  rules: {

    "@typescript-eslint/no-confusing-void-expression": "error"

  }

});
```

.eslintrc.cjs

```js
module.exports = {

  "rules": {

    "@typescript-eslint/no-confusing-void-expression": "error"

  }

};
```

[Try this rule in the playground ↗](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6Jge1rI6YDNYyZgHNaANw6UAJvQAexaCiG90URNGgdokcGAC%2BIPUA)

## Examples

- ❌ Incorrect
- ✅ Correct

```ts
// somebody forgot that `alert` doesn't return anything

const response = alert('Are you sure?');

console.log(alert('Are you sure?'));

// it's not obvious whether the chained promise will contain the response (fixable)

promise.then(value => window.postMessage(value));

// it looks like we are returning the result of `console.error` (fixable)

function doSomething() {

  if (!somethingToDo) {

    return console.error('Nothing to do!');

  }

  console.log('Doing a thing...');

}
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6Jge1rI6YDNYyZgHNaANw6UAJvQAexaCiG90URNGgdokcGAC%2BIPUA&code=PTAEGcHsFsFMCNIBMCeoBmkBOBzSAXUfACwENCADUgG1i3wtCUlnADsByQrWfAVyxtQpNihIBLNjgBQAY0htw3VgAcF4WKAC8w2vQAUHAII9QKSHwgDYAfg4BKANxz1kWgDpqkHPpp18hiaa5pbg1nb2TtLSIKDi%2BBzgoGwEoJDwAG7iFkkA7sS8BVhEBaCyZJKwSKAqWDDiGqC54tTUZQr4pJIlmjzgaoqa%2BujiAB6k8LT20rX1Gu4ksGz6GTR8mloAfE2SzLnuakoAsqzgpDiwK2uwkc4xYPGgXpAA1knU4i%2BauZqkpjz8QSSHA9UB9PjUQiQdCgCjyRRuWDuOh1LCMYZjCZTaToPhsWT4bJCZgAZRghWB%2BnsoAA3tJQHEYfoAIRQOASKQAFUgABFINS6QyGQCBEJ4VAPCjsIYAHIEYjAoiQJiQZkOZwMgC%2B0QZ4sRnm8hj5itIJWB7gt6ukmqAA&fileType=.ts)

```ts
// just a regular void function in a statement position

alert('Hello, world!');

// this function returns a boolean value so it's ok

const response = confirm('Are you sure?');

console.log(confirm('Are you sure?'));

// now it's obvious that `postMessage` doesn't return any response

promise.then(value => {

  window.postMessage(value);

});

// now it's explicit that we want to log the error and return early

function doSomething() {

  if (!somethingToDo) {

    console.error('Nothing to do!');

    return;

  }

  console.log('Doing a thing...');

}

// using logical expressions for their side effects is fine

cond && console.log('true');

cond || console.error('false');

cond ? console.log('true') : console.error('false');
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6Jge1rI6YDNYyZgHNaANw6UAJvQAexaCiG90URNGgdokcGAC%2BIPUA&code=PTAECsFcGcBdQIagE4FMDmkA2DmgG4D2AlgCagBmkAdgMazGHWjHNJwKyoC2q18AB0LRiDJgCgEWVMlgAKAOQAJVFiyEANKADuhZFlIBCBQEoA3OPEhQsABbFolGvUbM0sSMmqOkAI0KE0gjM%2BFKQqKDQhCywCo6EANbitExwKKjQQt4RALygKdQUxMjcigCCaKAAnoSQkZ6oAPymFgVR0gB06uhyBUUl5ZU1ddANzSbmltbUhNoxcaCEvviMMDa2nKAABkJwALIZ0AjoqFugpIQZ1Arw7p5s1FXpmamo4gLIhNwOqB12fHJQlhwqAcgA%2BUAAb3EoB0rAu2g6u1gB2gRxOgLCqEmAF9JlYwDM5qIFqgAB4CLDEWiidabbQRbTBeCwaLddYRGSfPDBch3LygVC4LBVcRUOhiZgXADKX1QdlYPRMUJhLAooDkhiivAV1HQABVCAARQjK6Gw2FtQK-Ll6RQAOUIuvQNmiF2Mkwt6Q8XgssJxlktqWtXUIPQUJsViHWio6cZa4gDBNAMCj3WpUkFFLQaNcjgoeg5xUiZE5FAoqHojgclFYbwK5AAZI38sHOt1FLBkOEEw3QAAffut7wh23IRQUKTQVC9pjkRrD9q-Ds3bsz5UALkXo%2BQ3InU-XZiAA&fileType=.ts)

## Options

This rule accepts the following options:

```ts
type Options = [

  {

    /** Whether to ignore "shorthand" `() =>` arrow functions: those without `{ ... }` braces. */

    ignoreArrowShorthand?: boolean;

    /** Whether to ignore returns that start with the `void` operator. */

    ignoreVoidOperator?: boolean;

    /** Whether to ignore returns from functions with explicit `void` return types and functions with contextual `void` return types. */

    ignoreVoidReturningFunctions?: boolean;

  },

];

const defaultOptions: Options = [

  {

    ignoreArrowShorthand: false,

    ignoreVoidOperator: false,

    ignoreVoidReturningFunctions: false,

  },

];
```

### `ignoreArrowShorthand`

Whether to ignore "shorthand" `() =>` arrow functions: those without `{ ... }` braces. Default: `false`.

It might be undesirable to wrap every arrow function shorthand expression.
Especially when using the Prettier formatter, which spreads such code across 3 lines instead of 1.

Examples of additional **correct** code with this option enabled:

```ts
promise.then(value => window.postMessage(value));
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6Jge1rI6YDNYyZgHNaANw6UAJvQAexaCiG90YANrhsORNGgdokADSatWLdkiVhnRQEFdHAO4BlABb78rgIZMpq-HCIJtgAvsEAupphIUA&code=A4Jw9gtglgzgpgOgC4As4DsAUA3AhgGwFc4ACAXgD4SB3KdAEzGoWDBiQFk4YZcBzODgLEAlCIDcQA&fileType=.ts)

### `ignoreVoidOperator`

Whether to ignore returns that start with the `void` operator. Default: `false`.

It might be preferable to only use some distinct syntax
to explicitly mark the confusing but valid usage of void expressions.
This option allows void expressions which are explicitly wrapped in the `void` operator.
This can help avoid confusion among other developers as long as they are made aware of this code style.

This option also changes the automatic fixes for common cases to use the `void` operator.
It also enables a suggestion fix to wrap the void expression with `void` operator for every problem reported.

Examples of additional **correct** code with this option enabled:

```ts
// now it's obvious that we don't expect any response

promise.then(value => void window.postMessage(value));

// now it's explicit that we don't want to return anything

function doSomething() {

  if (!somethingToDo) {

    return void console.error('Nothing to do!');

  }

  console.log('Doing a thing...');

}

// we are sure that we want to always log `undefined`

console.log(void alert('Hello, world!'));
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6Jge1rI6YDNYyZgHNaANw6UAJvQAexaCiG90YANrhsORNGgdokADSatWLdkiVhnRQDVJUgPKloAQ3z7V%2BOIhPYAvn4AupqB-kA&code=PTAEDsHsHdQSwC4HIDOpICMBudIFc0EALAQwVGgFNQATScJcygDwAdKBjck8AT1ABOlFK3opKAKFYDIAWzjiAdMUrgAFFhIAbPNQC8APlBZIcGhTjg60RaJQIAssJQkA5pQ3bdASm8BuCQkQCBh4ZDQWVi04DkRQYjIKajoGcmgecgRIQUoEPAFwUB5eYktXCQAzPHAuXEK6AGU5XKIytW9QAG8JUHgK0DUAQhRm0vBXABVIABFIDu7e3qE8guNTcw4xSC1KRUoBGQE1JAA5SDHXeOy6QaR-HtAAX0DezfARncUtSFdj2bKivFWuNFKC7gFnkEwFQikJQCh8tQEmlqOlwJlstp0rw0N9LgADao0SgVSyUGj4iRvD67PEadZFHYCBDHAASlC03wANBRIAItDRbr4-EA&fileType=.ts)

### `ignoreVoidReturningFunctions`

Whether to ignore returns from functions with explicit `void` return types and functions with contextual `void` return types. Default: `false`.

Some projects prefer allowing functions that explicitly return `void` to return `void` expressions. Doing so allows more writing more succinct functions.

note

This is technically risky as the `void`-returning function might actually be returning a value not seen by the type system.

```ts
function foo(): void {

  return console.log();

}

function onError(callback: () => void): void {

  callback();

}

onError(() => console.log('oops'));
```

[Open in Playground](https://typescript-eslint.io/play#eslintrc=N4KABGBEBOCuA2BTAzpAXGUEKQAIBcBPABxQGNoBLY-AWhXkoDt8B6Jge1rI6YDNYyZgHNaANw6UAJvQAexaCiG90YANrhsORNGgdokADSatWLdkiVhnRQDVJUgEqJ8saExEAxWEzL5KvKgY%2BHCIJtgAvuEAuppREUA&code=GYVwdgxgLglg9mABMOcAUBKAXIgbnGAE0QG8AoRRAJwFMoQqkIEBnOAGxoDp24BzTAG4yAXzJlQkWAkQIAolSpwqaCAEN27AEZqIAaxyZEAXgB8eAoWwWipConWad%2BoaPHzFytEbMPWHbl4BAHJUAAcWYIwMQSA&fileType=.ts)

## When Not To Use It

The return type of a function can be inspected by going to its definition or hovering over it in an IDE.
If you don't care about being explicit about the void type in actual code then don't use this rule.
Also, if you strongly prefer a concise coding style more strongly than any fear of `void`-related bugs then you can avoid this rule.

* * *

Type checked lint rules are more powerful than traditional lint rules, but also require configuring [type checked linting](https://typescript-eslint.io/getting-started/typed-linting).

See [Troubleshooting > Linting with Type Information > Performance](https://typescript-eslint.io/troubleshooting/typed-linting/performance) if you experience performance degradations after enabling type checked rules.

## Resources

- [Rule source](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/src/rules/no-confusing-void-expression.ts)
- [Test source](https://github.com/typescript-eslint/typescript-eslint/blob/main/packages/eslint-plugin/tests/rules/no-confusing-void-expression.test.ts)