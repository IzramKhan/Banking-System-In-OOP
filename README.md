# Banking System

A command-line banking system built in Python to practice OOP and unit testing with `pytest`.

## Project structure

```
├── Bank_.py        # Main banking system
└── test_bank.py    # pytest test suite
```

## Features

- Create users and accounts (Regular, Savings, Current)
- Deposit, withdraw, and transfer funds
- Freeze / unfreeze accounts
- Apply interest on savings accounts (5%)
- Overdraft support on current accounts (limit: $1000)
- Transaction history per account
- Close accounts

## Getting started

**Requirements:** Python 3.10+

```bash
pip install pytest

python Bank_.py
```

## Running tests

```bash
pytest test_bank.py -v
```

Tests cover: deposits, withdrawals, transfers, freeze/unfreeze, interest, overdraft, user creation, account creation, and account closure.

---

*Created by Izram Khan — April 2026*
