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
        missing.append("At least one lowercase English letter")
    if not any(char.isupper() for char in password):
        missing.append("At least one uppercase English letter")
    if not any(char.isdigit() for char in password):
        missing.append("At least one digit")
    if not any(char in SPECIAL_CHARACTERS for char in password):
        missing.append(f"At least one special character ({SPECIAL_CHARACTERS})")
    if len(password) < MINIMUM_LENGTH:
        missing.append(f"At least {MINIMUM_LENGTH} characters")
    return missing


def generate_password(length: int = 12) -> str:
    """Generate a password containing every required character category."""
    if length < MINIMUM_LENGTH:
        raise ValueError(f"Password length must be at least {MINIMUM_LENGTH}.")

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
    password = input("Enter a password to check: ")
    missing = missing_requirements(password)

    if not missing:
        print("Password strength: STRONG")
        print("All required conditions are satisfied.")
        return

    print("Password strength: WEAK")
    print("Missing conditions:")
    for requirement in missing:
        print(f"- {requirement}")

    print(f"\nSuggested strong password: {generate_password()}")
    print("Store passwords securely and do not reuse them across accounts.")


if __name__ == "__main__":
    run()
