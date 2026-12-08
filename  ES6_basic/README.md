# ES6 Basic

## Description

This project introduces the fundamentals of ECMAScript 6 (ES6), the sixth edition of JavaScript, released in 2015.

It focuses on modern JavaScript syntax and features that improve code readability, maintainability, and efficiency.

## Learning Objectives

At the end of this project, I should be able to explain:

- What ES6 is.
- New features introduced in ES6.
- The difference between `const` and `let`.
- Block-scoped variables.
- Arrow functions and default parameters.
- Rest and spread parameters.
- String templating using template literals.
- Object creation and properties in ES6.
- Iterators and `for...of` loops.

## Requirements

- Ubuntu 20.04 LTS.
- Node.js 20.x.x.
- npm 9.x.x.
- JavaScript files must use the `.js` extension.
- Jest is used for testing.
- ESLint is used for code analysis.
- All functions must be exported.
- All files must end with a new line.

## Project Setup

Install the project dependencies:

```bash
npm install
```

## Configuration Files

The project uses the following configuration files:

- `package.json`: Defines project dependencies and scripts.
- `babel.config.js`: Configures Babel to compile ES6 code.
- `.eslintrc.js`: Configures ESLint code quality rules.

## Tasks

| Task | Description | File |
|---|---|---|
| 0 | Const or let? | `0-constants.js` |
| 1 | Block Scope | `1-block-scoped.js` |
| 2 | Arrow functions | `2-arrow.js` |
| 3 | Parameter defaults | `3-default-parameter.js` |
| 4 | Rest parameter | `4-rest-parameter.js` |
| 5 | The wonders of spread syntax | `5-spread-operator.js` |
| 6 | Take advantage of template literals | `6-string-interpolation.js` |
| 7 | Object property value shorthand syntax | `7-getBudgetObject.js` |
| 8 | No need to create empty objects before adding in properties | `8-getBudgetCurrentYear.js` |
| 9 | ES6 method properties | `9-getFullBudget.js` |
| 10 | For...of Loops | `10-loops.js` |
| 11 | Iterator | `11-createEmployeesObject.js` |
| 12 | Let's create a report object | `12-createReportObject.js` |

## Execution

Run the project using Babel:

```bash
npm run dev <filename>
```

Run the tests:

```bash
npm test
```

Run ESLint:

```bash
npm run check-lint
```

Run all tests and lint checks:

```bash
npm run full-test
```

## Author

Holberton School Student