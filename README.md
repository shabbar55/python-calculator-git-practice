# Simple Python Calculator

A small command-line calculator for learning Python and practising Git and GitHub.

## Features

- Addition, subtraction, multiplication and division.
- Works with whole numbers and decimals.
- Displays an error for division by zero, invalid operations or invalid numbers.
- No extra Python packages are needed.

## How to run

Install Python 3 and Git. Open a terminal and run:

```bash
git clone https://github.com/shabbar55/python-calculator-git-practice.git
cd python-calculator-git-practice
python calculator.py
```

On systems where Python 3 is named `python3`, use `python3 calculator.py` instead.

## Example

```text
Simple Python Calculator
First number: 12
Operation (+, -, *, /): /
Second number: 3
Result: 4.0
```

## Git practice notes

The project started with a small README, then the calculator was added in a separate commit. This documentation commit explains how to clone and run it. A feature branch is used to add tests through a pull request before merging into main.

One important distinction is that a **commit** saves a version of the files, a **branch** provides a separate place to work, and a **pull request** lets changes be reviewed before merging. Cloning the public repository checks that someone else can obtain the project without needing local files or special packages.
