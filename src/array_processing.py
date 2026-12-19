"""Generate 100 random integers and calculate sliding three-value averages."""
from __future__ import annotations

import random


def calculate_moving_averages(values: list[int]) -> list[float]:
    """Return averages for every consecutive window of three values."""
    if len(values) < 3:
        raise ValueError("At least three values are required.")
    return [sum(values[index:index + 3]) / 3 for index in range(len(values) - 2)]


def run() -> None:
    values = [random.randint(1, 100) for _ in range(100)]
    averages = calculate_moving_averages(values)

    print("=== Random Array ===")
    print(values)
    print(f"\nOriginal array length: {len(values)}")
    print(f"Moving-average array length: {len(averages)}")
    print("\n=== Moving-Average Array ===")
    print(averages)
    print("\n=== Three-Value Moving-Average Details ===")
    for index, average in enumerate(averages):
        group = values[index:index + 3]
        print(f"Window {index + 1:02d}: {group} -> average = {average:.2f}")


if __name__ == "__main__":
    run()
