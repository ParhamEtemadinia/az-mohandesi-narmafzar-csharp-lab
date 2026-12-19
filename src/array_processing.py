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

    print("=== Araye-ye Tasadofi ===")
    print(values)
    print(f"\nTool-e araye-ye asli: {len(values)}")
    print(f"Tool-e araye-ye miangin-e harekati: {len(averages)}")
    print("\n=== Araye-ye Miangin-e Harekati ===")
    print(averages)
    print("\n=== Jozeyat-e Miangin-e Harekati-ye Se Adadi ===")
    for index, average in enumerate(averages):
        group = values[index:index + 3]
        print(f"Bakhsh {index + 1:02d}: {group} -> average = {average:.2f}")


if __name__ == "__main__":
    run()
