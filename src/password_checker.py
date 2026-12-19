"""Check password requirements and generate a compliant random password."""
from __future__ import annotations

import secrets
import string

SPECIAL_CHARACTERS = "!@#$%"
MINIMUM_LENGTH = 8


def missing_requirements(password: str) -> list[str]:
    """Return a list of password rules that are not satisfied."""
    missing = []
    if not any(char.islower() for char in password):
        missing.append("Hadaghal yek harf-e koochak-e englisi")
    if not any(char.isupper() for char in password):
        missing.append("Hadaghal yek harf-e bozorg-e englisi")
    if not any(char.isdigit() for char in password):
        missing.append("Hadaghal yek adad")
    if not any(char in SPECIAL_CHARACTERS for char in password):
        missing.append(f"Hadaghal yek karakter-e vizhe ({SPECIAL_CHARACTERS})")
    if len(password) < MINIMUM_LENGTH:
        missing.append(f"Hadaghal {MINIMUM_LENGTH} karakter")
    return missing


def generate_password(length: int = 12) -> str:
    """Generate a password containing every required character category."""
    if length < MINIMUM_LENGTH:
        raise ValueError(f"Tool-e ramz bayad hadaghal {MINIMUM_LENGTH}.")

    required = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(SPECIAL_CHARACTERS),
    ]
    alphabet = string.ascii_letters + string.digits + SPECIAL_CHARACTERS
    password_chars = required + [
        secrets.choice(alphabet) for _ in range(length - len(required))
    ]

    # Fisher-Yates shuffle using the cryptographically secure secrets module.
    for index in range(len(password_chars) - 1, 0, -1):
        swap_index = secrets.randbelow(index + 1)
        password_chars[index], password_chars[swap_index] = (
            password_chars[swap_index],
            password_chars[index],
        )
    return "".join(password_chars)


def run() -> None:
    password = input("Ramz-e oboor ra baraye barrasi vared konid: ")
    missing = missing_requirements(password)

    if not missing:
        print("Ghovat-e ramz: GHAVI")
        print("Tamam-e shart-haye mored-e niaz raayat shode-and.")
        return

    print("Ghovat-e ramz: ZAIF")
    print("Shart-haye anjam-nashode:")
    for requirement in missing:
        print(f"- {requirement}")

    print(f"\nRamz-e ghavi-ye pishnahadi: {generate_password()}")
    print("Ramz-haye oboor ra be shekl-e amn negahdari konid va dar hesab-haye mokhtalef az yek ramz estefade nakonid.")


if __name__ == "__main__":
    run()
