"""Terminal number guessing game with three difficulty levels."""
from __future__ import annotations

import random

DIFFICULTIES = {
    "1": ("Easy", 20, 7),
    "2": ("Medium", 50, 6),
    "3": ("Hard", 100, 5),
}


def play_round(level: str, rng: random.Random | None = None) -> bool:
    """Play one round. Return True if the player guesses correctly."""
    if level not in DIFFICULTIES:
        raise ValueError("Choose difficulty 1, 2, or 3.")

    generator = rng or random.Random()
    name, upper_bound, attempts = DIFFICULTIES[level]
    secret_number = generator.randint(1, upper_bound)
    print(f"\n{name}: Guess a number between 1 and {upper_bound}.")
    remaining = attempts

    while remaining > 0:
        try:
            guess = int(input(f"Your guess ({remaining} attempts left): ").strip())
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if not 1 <= guess <= upper_bound:
            print(f"Enter a number between 1 and {upper_bound}.")
            continue

        if guess == secret_number:
            print("Correct! You win.")
            return True

        remaining -= 1
        if guess < secret_number:
            print("Too low.")
        else:
            print("Too high.")
        if remaining:
            print(f"Attempts remaining: {remaining}")

    print(f"No attempts left. The correct number was {secret_number}.")
    return False


def run() -> None:
    print("=== Number Guessing Game ===")
    while True:
        print("\n1) Easy   (1-20, 7 attempts)")
        print("2) Medium (1-50, 6 attempts)")
        print("3) Hard   (1-100, 5 attempts)")
        level = input("Select difficulty: ").strip()

        if level not in DIFFICULTIES:
            print("Invalid difficulty. Please choose 1, 2, or 3.")
            continue

        play_round(level)
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    run()
