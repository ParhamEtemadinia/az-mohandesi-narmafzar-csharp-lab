# Exercise 5 — Number Guessing Game

## Goal
The computer selects a random number. The player chooses a difficulty, enters guesses, and receives higher/lower hints.

## Difficulty levels
| Level | Range | Attempts |
|---|---:|---:|
| Easy | 1–20 | 7 |
| Medium | 1–50 | 6 |
| Hard | 1–100 | 5 |

Invalid text and out-of-range guesses do not consume an attempt. A valid incorrect guess reduces the remaining attempts by one.

## Run
From the repository root:

```bash
python src/number_guessing.py
```

## Files
- `src/number_guessing.py`: game logic and terminal menu.
- `tests/test_number_guessing.py`: difficulty and input-flow tests.
