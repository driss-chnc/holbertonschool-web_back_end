# Node.js Basics

## Description

This project introduces the fundamentals of Node.js and server-side JavaScript development.

It focuses on understanding how JavaScript can be executed outside the browser, how to work with Node.js modules, how to access system information, and how to build basic HTTP servers using Node.js and Express.js.

## Learning Objectives

At the end of this project, I should be able to:

- Run JavaScript using Node.js.
- Use Node.js modules.
- Read files using specific Node.js modules.
- Use the `process` module to access command-line arguments and environment variables.
- Create a basic HTTP server using Node.js.
- Create an HTTP server using Express.js.
- Implement advanced routes with Express.js.
- Use ES6 with Node.js and Babel.
- Use Nodemon to improve the development workflow.

## Requirements

- Ubuntu 20.04 LTS.
- Node.js version 20.x.x.
- All JavaScript files must use the `.js` extension.
- All files must end with a new line.
- All functions and classes must be exported using `module.exports`.
- Code must pass ESLint checks and project tests.

## Project Structure

| File | Description |
|---|---|
| `0-console.js` | Displays a message in the standard output. |
| `database.csv` | Contains student database information. |
| `package.json` | Defines project dependencies and scripts. |
| `babel.config.js` | Configures Babel. |
| `.eslintrc.js` | Configures ESLint rules. |

## Installation

Clone the repository and navigate to the project directory:

```bash
git clone <repository-url>
cd holbertonschool-web_back_end/Node_JS_basic
```

Install the dependencies:

```bash
npm install
```

## Tasks

### Task 0 - Executing basic JavaScript with Node.js

**File:** `0-console.js`

Create a function named `displayMessage` that prints a string argument to STDOUT.

Example:

```javascript
function displayMessage(message) {
  console.log(message);
}

module.exports = displayMessage;
```

Usage:

```javascript
const displayMessage = require('./0-console');

displayMessage("Hello NodeJS!");
```

Expected output:

```text
Hello NodeJS!
```

## Testing

Run the project tests:

```bash
npm run test
```

Run ESLint:

```bash
npm run check-lint
```

Run the complete test suite:

```bash
npm run full-test
```

## Technologies

- JavaScript (ES6)
- Node.js
- Express.js
- Babel
- Mocha
- Chai
- ESLint
- Nodemon

## Author

Holberton School Student

