# Overview

`@typescript-eslint/eslint-plugin` includes over 100 rules that detect best practice violations, bugs, and/or stylistic issues specifically for TypeScript code. All of our rules are listed below.

tip

Instead of enabling rules one by one, we recommend using one of [our pre-defined configs](https://typescript-eslint.io/users/configs) to enable a large set of recommended rules.

## Rules [​](https://typescript-eslint.io/rules/\#rules "Direct link to Rules")

The rules are listed in alphabetical order. You can optionally filter them based on these categories:

_Config Group (⚙️)_

- ✅ recommended
- 🔒 strict
- 🎨 stylistic

_Metadata_

- 🔧 fixable
- 💡 has suggestions
- 💭 type checked
- 🧱 extension
- 💀 deprecated

(These categories are explained in [more detail below](https://typescript-eslint.io/rules/#filtering).)

| Rule | ⚙️ | 🔧 | 💭 | 🧱 | 💀 |
| --- | --- | --- | --- | --- | --- |
| [`@typescript-eslint/adjacent-overload-signatures`](https://typescript-eslint.io/rules/adjacent-overload-signatures/)<br>Require that function overload signatures be consecutive | 🎨 |  |  |  |  |
| [`@typescript-eslint/array-type`](https://typescript-eslint.io/rules/array-type/)<br>Require consistently using either `T[]` or `Array<T>` for arrays | 🎨 | 🔧 |  |  |  |
| [`@typescript-eslint/await-thenable`](https://typescript-eslint.io/rules/await-thenable/)<br>Disallow awaiting a value that is not a Thenable | ✅ | 💡 | 💭 |  |  |
| [`@typescript-eslint/ban-ts-comment`](https://typescript-eslint.io/rules/ban-ts-comment/)<br>Disallow `@ts-<directive>` comments or require descriptions after directives | ✅ | 💡 |  |  |  |
| [`@typescript-eslint/ban-tslint-comment`](https://typescript-eslint.io/rules/ban-tslint-comment/)<br>Disallow `// tslint:<rule-flag>` comments | 🎨 | 🔧 |  |  |  |
| [`@typescript-eslint/class-literal-property-style`](https://typescript-eslint.io/rules/class-literal-property-style/)<br>Enforce that literals on classes are exposed in a consistent style | 🎨 | 💡 |  |  |  |
| [`@typescript-eslint/class-methods-use-this`](https://typescript-eslint.io/rules/class-methods-use-this/)<br>Enforce that class methods utilize `this` |  |  |  | 🧱 |  |
| [`@typescript-eslint/consistent-generic-constructors`](https://typescript-eslint.io/rules/consistent-generic-constructors/)<br>Enforce specifying generic type arguments on type annotation or constructor name of a constructor call | 🎨 | 🔧 |  |  |  |
| [`@typescript-eslint/consistent-indexed-object-style`](https://typescript-eslint.io/rules/consistent-indexed-object-style/)<br>Require or disallow the `Record` type | 🎨 | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/consistent-return`](https://typescript-eslint.io/rules/consistent-return/)<br>Require `return` statements to either always or never specify values |  |  | 💭 | 🧱 |  |
| [`@typescript-eslint/consistent-type-assertions`](https://typescript-eslint.io/rules/consistent-type-assertions/)<br>Enforce consistent usage of type assertions | 🎨 | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/consistent-type-definitions`](https://typescript-eslint.io/rules/consistent-type-definitions/)<br>Enforce type definitions to consistently use either `interface` or `type` | 🎨 | 🔧 |  |  |  |
| [`@typescript-eslint/consistent-type-exports`](https://typescript-eslint.io/rules/consistent-type-exports/)<br>Enforce consistent usage of type exports |  | 🔧 | 💭 |  |  |
| [`@typescript-eslint/consistent-type-imports`](https://typescript-eslint.io/rules/consistent-type-imports/)<br>Enforce consistent usage of type imports |  | 🔧 |  |  |  |
| [`@typescript-eslint/default-param-last`](https://typescript-eslint.io/rules/default-param-last/) ❄️<br>Enforce default parameters to be last |  |  |  | 🧱 |  |
| [`@typescript-eslint/dot-notation`](https://typescript-eslint.io/rules/dot-notation/) ❄️<br>Enforce dot notation whenever possible | 🎨 | 🔧 | 💭 | 🧱 |  |
| [`@typescript-eslint/explicit-function-return-type`](https://typescript-eslint.io/rules/explicit-function-return-type/)<br>Require explicit return types on functions and class methods |  |  |  |  |  |
| [`@typescript-eslint/explicit-member-accessibility`](https://typescript-eslint.io/rules/explicit-member-accessibility/)<br>Require explicit accessibility modifiers on class properties and methods |  | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/explicit-module-boundary-types`](https://typescript-eslint.io/rules/explicit-module-boundary-types/)<br>Require explicit return and argument types on exported functions' and classes' public class methods |  |  |  |  |  |
| [`@typescript-eslint/init-declarations`](https://typescript-eslint.io/rules/init-declarations/) ❄️<br>Require or disallow initialization in variable declarations |  |  |  | 🧱 |  |
| [`@typescript-eslint/max-params`](https://typescript-eslint.io/rules/max-params/)<br>Enforce a maximum number of parameters in function definitions |  |  |  | 🧱 |  |
| [`@typescript-eslint/member-ordering`](https://typescript-eslint.io/rules/member-ordering/) ❄️<br>Require a consistent member declaration order |  |  |  |  |  |
| [`@typescript-eslint/method-signature-style`](https://typescript-eslint.io/rules/method-signature-style/)<br>Enforce using a particular method signature syntax |  | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/naming-convention`](https://typescript-eslint.io/rules/naming-convention/) ❄️<br>Enforce naming conventions for everything across a codebase |  |  | 💭 |  |  |
| [`@typescript-eslint/no-array-constructor`](https://typescript-eslint.io/rules/no-array-constructor/)<br>Disallow generic `Array` constructors | ✅ | 🔧 |  | 🧱 |  |
| [`@typescript-eslint/no-array-delete`](https://typescript-eslint.io/rules/no-array-delete/)<br>Disallow using the `delete` operator on array values | ✅ | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-base-to-string`](https://typescript-eslint.io/rules/no-base-to-string/)<br>Require `.toString()` and `.toLocaleString()` to only be called on objects which provide useful information when stringified | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-confusing-non-null-assertion`](https://typescript-eslint.io/rules/no-confusing-non-null-assertion/)<br>Disallow non-null assertion in locations that may be confusing | 🎨 | 💡 |  |  |  |
| [`@typescript-eslint/no-confusing-void-expression`](https://typescript-eslint.io/rules/no-confusing-void-expression/)<br>Require expressions of type void to appear in statement position | 🔒 | 🔧<br>💡 | 💭 |  |  |
| [`@typescript-eslint/no-deprecated`](https://typescript-eslint.io/rules/no-deprecated/)<br>Disallow using code marked as `@deprecated` | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/no-dupe-class-members`](https://typescript-eslint.io/rules/no-dupe-class-members/)<br>Disallow duplicate class members |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-duplicate-enum-values`](https://typescript-eslint.io/rules/no-duplicate-enum-values/)<br>Disallow duplicate enum member values | ✅ |  |  |  |  |
| [`@typescript-eslint/no-duplicate-type-constituents`](https://typescript-eslint.io/rules/no-duplicate-type-constituents/)<br>Disallow duplicate constituents of union or intersection types | ✅ | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-dynamic-delete`](https://typescript-eslint.io/rules/no-dynamic-delete/)<br>Disallow using the `delete` operator on computed key expressions | 🔒 |  |  |  |  |
| [`@typescript-eslint/no-empty-function`](https://typescript-eslint.io/rules/no-empty-function/)<br>Disallow empty functions | 🎨 | 💡 |  | 🧱 |  |
| [`@typescript-eslint/no-empty-interface`](https://typescript-eslint.io/rules/no-empty-interface/)<br>Disallow the declaration of empty interfaces |  | 🔧<br>💡 |  |  | 💀 |
| [`@typescript-eslint/no-empty-object-type`](https://typescript-eslint.io/rules/no-empty-object-type/)<br>Disallow accidentally using the "empty object" type | ✅ | 💡 |  |  |  |
| [`@typescript-eslint/no-explicit-any`](https://typescript-eslint.io/rules/no-explicit-any/)<br>Disallow the `any` type | ✅ | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/no-extra-non-null-assertion`](https://typescript-eslint.io/rules/no-extra-non-null-assertion/)<br>Disallow extra non-null assertions | ✅ | 🔧 |  |  |  |
| [`@typescript-eslint/no-extraneous-class`](https://typescript-eslint.io/rules/no-extraneous-class/)<br>Disallow classes used as namespaces | 🔒 |  |  |  |  |
| [`@typescript-eslint/no-floating-promises`](https://typescript-eslint.io/rules/no-floating-promises/)<br>Require Promise-like statements to be handled appropriately | ✅ | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-for-in-array`](https://typescript-eslint.io/rules/no-for-in-array/)<br>Disallow iterating over an array with a for-in loop | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-generated-empty-object-type`](https://typescript-eslint.io/rules/no-generated-empty-object-type/)<br>Disallow type operations that resolve to the "empty object" type | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/no-implied-eval`](https://typescript-eslint.io/rules/no-implied-eval/)<br>Disallow the use of `eval()`-like functions | ✅ |  | 💭 | 🧱 |  |
| [`@typescript-eslint/no-import-type-side-effects`](https://typescript-eslint.io/rules/no-import-type-side-effects/)<br>Enforce the use of top-level import type qualifier when an import only has specifiers with inline type qualifiers |  | 🔧 |  |  |  |
| [`@typescript-eslint/no-inferrable-types`](https://typescript-eslint.io/rules/no-inferrable-types/)<br>Disallow explicit type declarations for variables or parameters initialized to a number, string, or boolean | 🎨 | 🔧 |  |  |  |
| [`@typescript-eslint/no-invalid-this`](https://typescript-eslint.io/rules/no-invalid-this/)<br>Disallow `this` keywords outside of classes or class-like objects |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-invalid-void-type`](https://typescript-eslint.io/rules/no-invalid-void-type/)<br>Disallow `void` type outside of generic or return types | 🔒 |  |  |  |  |
| [`@typescript-eslint/no-loop-func`](https://typescript-eslint.io/rules/no-loop-func/)<br>Disallow function declarations that contain unsafe references inside loop statements |  |  |  | 🧱 | 💀 |
| [`@typescript-eslint/no-loss-of-precision`](https://typescript-eslint.io/rules/no-loss-of-precision/)<br>Disallow literal numbers that lose precision |  |  |  | 🧱 | 💀 |
| [`@typescript-eslint/no-magic-numbers`](https://typescript-eslint.io/rules/no-magic-numbers/) ❄️<br>Disallow magic numbers |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-meaningless-void-operator`](https://typescript-eslint.io/rules/no-meaningless-void-operator/)<br>Disallow the `void` operator except when used to discard a value | 🔒 | 🔧<br>💡 | 💭 |  |  |
| [`@typescript-eslint/no-misleading-return-type`](https://typescript-eslint.io/rules/no-misleading-return-type/)<br>Disallow return type annotations containing types not required by returned expressions |  |  | 💭 |  |  |
| [`@typescript-eslint/no-misused-new`](https://typescript-eslint.io/rules/no-misused-new/)<br>Enforce valid definition of `new` and `constructor` | ✅ |  |  |  |  |
| [`@typescript-eslint/no-misused-promises`](https://typescript-eslint.io/rules/no-misused-promises/)<br>Disallow Promises in places not designed to handle them | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-misused-spread`](https://typescript-eslint.io/rules/no-misused-spread/)<br>Disallow using the spread operator when it might cause unexpected behavior | 🔒 | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-mixed-enums`](https://typescript-eslint.io/rules/no-mixed-enums/)<br>Disallow enums from having both number and string members | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/no-namespace`](https://typescript-eslint.io/rules/no-namespace/)<br>Disallow TypeScript namespaces | ✅ |  |  |  |  |
| [`@typescript-eslint/no-non-null-asserted-nullish-coalescing`](https://typescript-eslint.io/rules/no-non-null-asserted-nullish-coalescing/)<br>Disallow non-null assertions in the left operand of a nullish coalescing operator | 🔒 | 💡 |  |  |  |
| [`@typescript-eslint/no-non-null-asserted-optional-chain`](https://typescript-eslint.io/rules/no-non-null-asserted-optional-chain/)<br>Disallow non-null assertions after an optional chain expression | ✅ | 💡 |  |  |  |
| [`@typescript-eslint/no-non-null-assertion`](https://typescript-eslint.io/rules/no-non-null-assertion/)<br>Disallow non-null assertions using the `!` postfix operator | 🔒 | 💡 |  |  |  |
| [`@typescript-eslint/no-redeclare`](https://typescript-eslint.io/rules/no-redeclare/)<br>Disallow variable redeclaration |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-redundant-type-constituents`](https://typescript-eslint.io/rules/no-redundant-type-constituents/)<br>Disallow members of unions and intersections that do nothing or override type information | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-require-imports`](https://typescript-eslint.io/rules/no-require-imports/)<br>Disallow invocation of `require()` | ✅ |  |  |  |  |
| [`@typescript-eslint/no-restricted-imports`](https://typescript-eslint.io/rules/no-restricted-imports/)<br>Disallow specified modules when loaded by `import` |  |  |  | 🧱 | 💀 |
| [`@typescript-eslint/no-restricted-types`](https://typescript-eslint.io/rules/no-restricted-types/)<br>Disallow certain types |  | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/no-shadow`](https://typescript-eslint.io/rules/no-shadow/)<br>Disallow variable declarations from shadowing variables declared in the outer scope |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-this-alias`](https://typescript-eslint.io/rules/no-this-alias/)<br>Disallow aliasing `this` | ✅ |  |  |  |  |
| [`@typescript-eslint/no-type-alias`](https://typescript-eslint.io/rules/no-type-alias/)<br>Disallow type aliases |  |  |  |  | 💀 |
| [`@typescript-eslint/no-unnecessary-boolean-literal-compare`](https://typescript-eslint.io/rules/no-unnecessary-boolean-literal-compare/)<br>Disallow unnecessary equality comparisons against boolean literals | 🔒 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-condition`](https://typescript-eslint.io/rules/no-unnecessary-condition/)<br>Disallow conditionals where the type is always truthy or always falsy | 🔒 | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-parameter-property-assignment`](https://typescript-eslint.io/rules/no-unnecessary-parameter-property-assignment/)<br>Disallow unnecessary assignment of constructor property parameter |  |  |  |  |  |
| [`@typescript-eslint/no-unnecessary-qualifier`](https://typescript-eslint.io/rules/no-unnecessary-qualifier/)<br>Disallow unnecessary namespace qualifiers |  | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-template-expression`](https://typescript-eslint.io/rules/no-unnecessary-template-expression/)<br>Disallow unnecessary template expressions | 🔒 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-type-annotations`](https://typescript-eslint.io/rules/no-unnecessary-type-annotations/)<br>Disallow type annotations that are the same as the type TypeScript would infer | 🔒 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-type-arguments`](https://typescript-eslint.io/rules/no-unnecessary-type-arguments/)<br>Disallow type arguments that are equal to the default | 🔒 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-type-assertion`](https://typescript-eslint.io/rules/no-unnecessary-type-assertion/)<br>Disallow type assertions that do not change the type of an expression | ✅ | 🔧 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-type-constraint`](https://typescript-eslint.io/rules/no-unnecessary-type-constraint/)<br>Disallow unnecessary constraints on generic types | ✅ | 💡 |  |  |  |
| [`@typescript-eslint/no-unnecessary-type-conversion`](https://typescript-eslint.io/rules/no-unnecessary-type-conversion/)<br>Disallow conversion idioms when they do not change the type or value of the expression | 🔒 | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-unnecessary-type-parameters`](https://typescript-eslint.io/rules/no-unnecessary-type-parameters/)<br>Disallow type parameters that aren't used multiple times | 🔒 | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-argument`](https://typescript-eslint.io/rules/no-unsafe-argument/)<br>Disallow calling a function with a value with type `any` | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-assignment`](https://typescript-eslint.io/rules/no-unsafe-assignment/)<br>Disallow assigning a value with type `any` to variables and properties | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-call`](https://typescript-eslint.io/rules/no-unsafe-call/)<br>Disallow calling a value with type `any` | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-class-instance-assignment`](https://typescript-eslint.io/rules/no-unsafe-class-instance-assignment/)<br>Disallow assigning non-instance values to class instance typed locations | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-declaration-merging`](https://typescript-eslint.io/rules/no-unsafe-declaration-merging/)<br>Disallow unsafe declaration merging | ✅ |  |  |  |  |
| [`@typescript-eslint/no-unsafe-enum-assignment`](https://typescript-eslint.io/rules/no-unsafe-enum-assignment/)<br>Disallow assigning non-enum values to enum typed locations | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-enum-comparison`](https://typescript-eslint.io/rules/no-unsafe-enum-comparison/)<br>Disallow comparing an enum value with a non-enum value | ✅ | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-function-type`](https://typescript-eslint.io/rules/no-unsafe-function-type/)<br>Disallow using the unsafe built-in Function type | ✅ |  |  |  |  |
| [`@typescript-eslint/no-unsafe-member-access`](https://typescript-eslint.io/rules/no-unsafe-member-access/)<br>Disallow member access on a value with type `any` | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-never`](https://typescript-eslint.io/rules/no-unsafe-never/)<br>Disallow using a value with type `never` | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-operand`](https://typescript-eslint.io/rules/no-unsafe-operand/)<br>Disallow arithmetic, bitwise, and relational operations on a value with type `any` |  |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-return`](https://typescript-eslint.io/rules/no-unsafe-return/)<br>Disallow returning a value with type `any` from a function | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-type-assertion`](https://typescript-eslint.io/rules/no-unsafe-type-assertion/)<br>Disallow type assertions that narrow a type |  |  | 💭 |  |  |
| [`@typescript-eslint/no-unsafe-unary-minus`](https://typescript-eslint.io/rules/no-unsafe-unary-minus/)<br>Require unary negation to take a number | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/no-unused-destructure-type-properties`](https://typescript-eslint.io/rules/no-unused-destructure-type-properties/)<br>Disallow members of inline object types that are never destructured | 🔒 | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-unused-expressions`](https://typescript-eslint.io/rules/no-unused-expressions/)<br>Disallow unused expressions | ✅ |  |  | 🧱 |  |
| [`@typescript-eslint/no-unused-private-class-members`](https://typescript-eslint.io/rules/no-unused-private-class-members/)<br>Disallow unused private class members |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-unused-vars`](https://typescript-eslint.io/rules/no-unused-vars/)<br>Disallow unused variables | ✅ | 🔧<br>💡 |  | 🧱 |  |
| [`@typescript-eslint/no-use-before-define`](https://typescript-eslint.io/rules/no-use-before-define/)<br>Disallow the use of variables before they are defined |  |  |  | 🧱 |  |
| [`@typescript-eslint/no-useless-constructor`](https://typescript-eslint.io/rules/no-useless-constructor/)<br>Disallow unnecessary constructors | 🔒 | 💡 |  | 🧱 |  |
| [`@typescript-eslint/no-useless-default-assignment`](https://typescript-eslint.io/rules/no-useless-default-assignment/)<br>Disallow default values that will never be used | 🔒 | 💡 | 💭 |  |  |
| [`@typescript-eslint/no-useless-empty-export`](https://typescript-eslint.io/rules/no-useless-empty-export/)<br>Disallow empty exports that don't change anything in a module file |  | 🔧 |  |  |  |
| [`@typescript-eslint/no-var-requires`](https://typescript-eslint.io/rules/no-var-requires/)<br>Disallow `require` statements except in import statements |  |  |  |  | 💀 |
| [`@typescript-eslint/no-wrapper-object-types`](https://typescript-eslint.io/rules/no-wrapper-object-types/)<br>Disallow using confusing built-in primitive class wrappers | ✅ | 🔧 |  |  |  |
| [`@typescript-eslint/non-nullable-type-assertion-style`](https://typescript-eslint.io/rules/non-nullable-type-assertion-style/)<br>Enforce non-null assertions over explicit type assertions | 🎨 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/only-throw-error`](https://typescript-eslint.io/rules/only-throw-error/)<br>Disallow throwing non-`Error` values as exceptions | ✅ |  | 💭 | 🧱 |  |
| [`@typescript-eslint/parameter-properties`](https://typescript-eslint.io/rules/parameter-properties/)<br>Require or disallow parameter properties in class constructors |  |  |  |  |  |
| [`@typescript-eslint/prefer-as-const`](https://typescript-eslint.io/rules/prefer-as-const/)<br>Enforce the use of `as const` over literal type | ✅ | 🔧<br>💡 |  |  |  |
| [`@typescript-eslint/prefer-at`](https://typescript-eslint.io/rules/prefer-at/)<br>Enforce using `.at()` with a negative index over subtracting from `.length` |  | 💡 | 💭 |  |  |
| [`@typescript-eslint/prefer-destructuring`](https://typescript-eslint.io/rules/prefer-destructuring/) ❄️<br>Require destructuring from arrays and/or objects |  | 🔧 | 💭 | 🧱 |  |
| [`@typescript-eslint/prefer-enum-initializers`](https://typescript-eslint.io/rules/prefer-enum-initializers/)<br>Require each enum member value to be explicitly initialized |  | 💡 |  |  |  |
| [`@typescript-eslint/prefer-find`](https://typescript-eslint.io/rules/prefer-find/)<br>Enforce the use of Array.prototype.find() over Array.prototype.filter() followed by \[0\] when looking for a single result | 🎨 | 💡 | 💭 |  |  |
| [`@typescript-eslint/prefer-for-of`](https://typescript-eslint.io/rules/prefer-for-of/)<br>Enforce the use of `for-of` loop over the standard `for` loop where possible | 🎨 | 💡 |  |  |  |
| [`@typescript-eslint/prefer-function-type`](https://typescript-eslint.io/rules/prefer-function-type/)<br>Enforce using function types instead of interfaces with call signatures | 🎨 | 🔧 |  |  |  |
| [`@typescript-eslint/prefer-includes`](https://typescript-eslint.io/rules/prefer-includes/)<br>Enforce `includes` method over `indexOf` method | 🎨 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/prefer-literal-enum-member`](https://typescript-eslint.io/rules/prefer-literal-enum-member/)<br>Require all enum members to be literal values | 🔒 |  |  |  |  |
| [`@typescript-eslint/prefer-namespace-keyword`](https://typescript-eslint.io/rules/prefer-namespace-keyword/)<br>Require using `namespace` keyword over `module` keyword to declare custom TypeScript modules | ✅ | 🔧 |  |  |  |
| [`@typescript-eslint/prefer-nullish-coalescing`](https://typescript-eslint.io/rules/prefer-nullish-coalescing/)<br>Enforce using the nullish coalescing operator instead of logical assignments or chaining | 🎨 | 💡 | 💭 |  |  |
| [`@typescript-eslint/prefer-optional-chain`](https://typescript-eslint.io/rules/prefer-optional-chain/)<br>Enforce using concise optional chain expressions instead of chained logical ands, negated logical ors, or empty objects | 🎨 | 🔧<br>💡 | 💭 |  |  |
| [`@typescript-eslint/prefer-promise-reject-errors`](https://typescript-eslint.io/rules/prefer-promise-reject-errors/)<br>Require using Error objects as Promise rejection reasons | ✅ |  | 💭 | 🧱 |  |
| [`@typescript-eslint/prefer-readonly`](https://typescript-eslint.io/rules/prefer-readonly/)<br>Require private members to be marked as `readonly` if they're never modified outside of the constructor |  | 🔧 | 💭 |  |  |
| [`@typescript-eslint/prefer-readonly-parameter-types`](https://typescript-eslint.io/rules/prefer-readonly-parameter-types/)<br>Require function parameters to be typed as `readonly` to prevent accidental mutation of inputs |  |  | 💭 |  |  |
| [`@typescript-eslint/prefer-reduce-type-parameter`](https://typescript-eslint.io/rules/prefer-reduce-type-parameter/)<br>Enforce using type parameter when calling `Array#reduce` instead of using a type assertion | 🔒 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/prefer-regexp-exec`](https://typescript-eslint.io/rules/prefer-regexp-exec/)<br>Enforce `RegExp#exec` over `String#match` if no global flag is provided | 🎨 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/prefer-return-this-type`](https://typescript-eslint.io/rules/prefer-return-this-type/)<br>Enforce that `this` is used when only `this` type is returned | 🔒 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/prefer-string-starts-ends-with`](https://typescript-eslint.io/rules/prefer-string-starts-ends-with/)<br>Enforce using `String#startsWith` and `String#endsWith` over other equivalent methods of checking substrings | 🎨 | 🔧 | 💭 |  |  |
| [`@typescript-eslint/prefer-ts-expect-error`](https://typescript-eslint.io/rules/prefer-ts-expect-error/)<br>Enforce using `@ts-expect-error` over `@ts-ignore` |  | 🔧 |  |  | 💀 |
| [`@typescript-eslint/promise-function-async`](https://typescript-eslint.io/rules/promise-function-async/)<br>Require any function or method that returns a Promise to be marked async |  | 🔧 | 💭 |  |  |
| [`@typescript-eslint/related-getter-setter-pairs`](https://typescript-eslint.io/rules/related-getter-setter-pairs/)<br>Enforce that `get()` types should be assignable to their equivalent `set()` type | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/require-array-sort-compare`](https://typescript-eslint.io/rules/require-array-sort-compare/)<br>Require `Array#sort` and `Array#toSorted` calls to always provide a `compareFunction` |  |  | 💭 |  |  |
| [`@typescript-eslint/require-await`](https://typescript-eslint.io/rules/require-await/)<br>Disallow async functions which do not return promises and have no `await` expression | ✅ | 💡 | 💭 | 🧱 |  |
| [`@typescript-eslint/require-types-exports`](https://typescript-eslint.io/rules/require-types-exports/)<br>Require exporting types that are used in exports |  |  |  |  |  |
| [`@typescript-eslint/restrict-comparison-operands`](https://typescript-eslint.io/rules/restrict-comparison-operands/)<br>Disallow using `<`, `<=`, `>`, and `>=` on objects that do not define how to convert to a primitive | 🔒 |  | 💭 |  |  |
| [`@typescript-eslint/restrict-plus-operands`](https://typescript-eslint.io/rules/restrict-plus-operands/)<br>Require both operands of addition to be the same type and be `bigint`, `number`, or `string` | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/restrict-template-expressions`](https://typescript-eslint.io/rules/restrict-template-expressions/)<br>Enforce template literal expressions to be of `string` type | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/return-await`](https://typescript-eslint.io/rules/return-await/)<br>Enforce consistent awaiting of returned promises | 🔒 | 🔧<br>💡 | 💭 |  |  |
| [`@typescript-eslint/sort-type-constituents`](https://typescript-eslint.io/rules/sort-type-constituents/)<br>Enforce constituents of a type union/intersection to be sorted alphabetically |  | 🔧<br>💡 |  |  | 💀 |
| [`@typescript-eslint/strict-boolean-expressions`](https://typescript-eslint.io/rules/strict-boolean-expressions/)<br>Disallow certain types in boolean expressions |  | 💡 | 💭 |  |  |
| [`@typescript-eslint/strict-void-return`](https://typescript-eslint.io/rules/strict-void-return/)<br>Disallow passing a value-returning function in a position accepting a void function |  | 💡 | 💭 |  |  |
| [`@typescript-eslint/switch-exhaustiveness-check`](https://typescript-eslint.io/rules/switch-exhaustiveness-check/)<br>Require switch-case statements to be exhaustive |  | 💡 | 💭 |  |  |
| [`@typescript-eslint/triple-slash-reference`](https://typescript-eslint.io/rules/triple-slash-reference/)<br>Disallow certain triple slash directives in favor of ES6-style import declarations | ✅ |  |  |  |  |
| [`@typescript-eslint/typedef`](https://typescript-eslint.io/rules/typedef/)<br>Require type annotations in certain places |  |  |  |  | 💀 |
| [`@typescript-eslint/unbound-method`](https://typescript-eslint.io/rules/unbound-method/)<br>Enforce unbound methods are called with their expected scope | ✅ |  | 💭 |  |  |
| [`@typescript-eslint/unified-signatures`](https://typescript-eslint.io/rules/unified-signatures/)<br>Disallow two overloads that could be unified into one with a union or an optional/rest parameter | 🔒 |  |  |  |  |
| [`@typescript-eslint/use-unknown-in-catch-callback-variable`](https://typescript-eslint.io/rules/use-unknown-in-catch-callback-variable/)<br>Enforce typing arguments in Promise rejection callbacks as `unknown` | 🔒 | 💡 | 💭 |  |  |

## Filtering [​](https://typescript-eslint.io/rules/\#filtering "Direct link to Filtering")

### Config Group (⚙️) [​](https://typescript-eslint.io/rules/\#config-group-%EF%B8%8F "Direct link to Config Group (⚙️)")

"Config Group" refers to the [pre-defined config](https://typescript-eslint.io/users/configs) that includes the rule. Extending from a configuration preset allow for enabling a large set of recommended rules all at once.

### Metadata [​](https://typescript-eslint.io/rules/\#metadata "Direct link to Metadata")

- `🔧 fixable` refers to whether the rule contains an [ESLint `--fix` auto-fixer](https://eslint.org/docs/latest/use/command-line-interface#--fix).
- `💡 has suggestions`refers to whether the rule contains an ESLint suggestion fixer.

  - Sometimes, it is not safe to automatically fix the code with an auto-fixer. But in these cases, we often have a good guess of what the correct fix should be, and we can provide it as a suggestion to the developer.
- `💭 requires type information` refers to whether the rule requires [typed linting](https://typescript-eslint.io/getting-started/typed-linting).
- `🧱 extension rule` means that the rule is an extension of an [core ESLint rule](https://eslint.org/docs/latest/rules) (see [Extension Rules](https://typescript-eslint.io/rules/#extension-rules)).
- `💀 deprecated rule` means that the rule should no longer be used and will be removed from the plugin in a future version.

## Extension Rules [​](https://typescript-eslint.io/rules/\#extension-rules "Direct link to Extension Rules")

Some core ESLint rules do not support TypeScript syntax: either they crash, ignore the syntax, or falsely report against it.
In these cases, we create what we call an "extension rule": a rule within our plugin that has the same functionality, but also supports TypeScript.

Extension rules generally completely replace the base rule from ESLint core.
If the base rule is enabled in a config you extend from, you'll need to disable the base rule:

```js
module.exports = {

  extends: ['eslint:recommended'],

  rules: {

    // Note: you must disable the base rule as it can report incorrect errors

    'no-unused-vars': 'off',

    '@typescript-eslint/no-unused-vars': 'error',

  },

};
```

[Search for `🧱 extension rule`s](https://typescript-eslint.io/rules/?=extension#rules) in this page to see all extension rules.

## Frozen Rules [​](https://typescript-eslint.io/rules/\#frozen-rules "Direct link to Frozen Rules")

When rules are feature complete, they are marked as frozen (indicated with ❄️ in the documentation). This applies to standalone rules that are complete, as well as [extension rules](https://typescript-eslint.io/rules/#extension-rules) whose underlying core ESLint rules are frozen. After that point, we expect users to use [disable comments](https://eslint.org/docs/latest/use/configure/rules#use-configuration-comments) when they find an edge case that isn’t covered.

When a rule is frozen, it means:

- **Bug fixes**: We will still fix confirmed bugs.
- **New ECMAScript features**: We will ensure compatibility with new ECMAScript features, meaning the rule will not break on new syntax.
- **TypeScript support**: We will ensure compatibility with TypeScript syntax, meaning the rule will not break on TypeScript syntax and violations are appropriate for TypeScript.
- **New options**: We will not add any new options unless an option is the only way to fix a bug or support a newly-added ECMAScript feature.

If you find that a frozen rule would work better for you with a change, we recommend copying the rule source code and modifying it to fit your needs.