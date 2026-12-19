# Exercise 4 — Password Strength Checker

## Goal
Read a password, check all five assignment requirements, list any missing conditions, and suggest a randomly generated password that satisfies them.

## Requirements
- At least one lowercase English letter.
- At least one uppercase English letter.
- At least one digit.
- At least one special character from `!@#$%`.
- At least 8 characters.

## Run
From the repository root:

```bash
python src/password_checker.py
```

## Files
- `src/password_checker.py`: validation and password generation.
- `tests/test_password_checker.py`: validation and generator tests.

The generator uses Python's `secrets` module rather than the ordinary pseudo-random module. The suggested password is displayed only in the terminal; do not share it or reuse it across accounts.
