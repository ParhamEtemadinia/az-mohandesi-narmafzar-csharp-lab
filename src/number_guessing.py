"""Terminal number guessing game with three difficulty levels."""
from __future__ import annotations

import random

DIFFICULTIES = {
    "1": ("Asan", 20, 7),
    "2": ("Motavaset", 50, 6),
    "3": ("Sakht", 100, 5),
}


def play_round(level: str, rng: random.Random | None = None) -> bool:
    """Play one round. Return True if the player guesses correctly."""
    if level not in DIFFICULTIES:
        raise ValueError("Daraje-ye sakhti 1, 2 ya 3 ra entekhab konid.")

    generator = rng or random.Random()
    name, upper_bound, attempts = DIFFICULTIES[level]
    secret_number = generator.randint(1, upper_bound)
    print(f"\n{name}: Yek adad bein-e 1 va {upper_bound}.")
    remaining = attempts

    while remaining > 0:
        try:
            guess = int(input(f"Hadse shoma ({remaining} forsat baghi mande): ").strip())
        except ValueError:
            print("Lotfan yek adad-e sahih vared konid.")
            continue

        if not 1 <= guess <= upper_bound:
            print(f"Yek adad bein-e 1 va {upper_bound}.")
            continue

        if guess == secret_number:
            print("Dorost ast! Shoma bordid.")
            return True

        remaining -= 1
        if guess < secret_number:
            print("Adad-e entekhabi kheyli koochak ast.")
        else:
            print("Adad-e entekhabi kheyli bozorg ast.")
        if remaining:
            print(f"Forsat-haye baghi mande: {remaining}")

    print(f"Forsati baghi namande. Adad-e dorost {secret_number}.")
    return False


def run() -> None:
    print("=== Bazi-ye Hadس-e Adad ===")
    while True:
        print("\n1) Asan   (1-20, 7 attempts)")
        print("2) Motavaset (1-50, 6 attempts)")
        print("3) Sakht   (1-100, 5 attempts)")
        level = input("Daraje-ye sakhti ra entekhab konid: ").strip()

        if level not in DIFFICULTIES:
            print("Daraje-ye sakhti namotabar ast. Lotfan 1, 2 ya 3 ra entekhab konid.")
            continue

        play_round(level)
        again = input("\nDobare bazi mikonid? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("Mamnoon ke bazi kardid!")
            break


if __name__ == "__main__":
    run()
