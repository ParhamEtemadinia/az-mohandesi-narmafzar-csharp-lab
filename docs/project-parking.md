# Exercise 6 — Parking Lot Management

## Goal
Build a terminal application that registers vehicle entries and exits by license plate and calculates the parking fee.

## Assignment tariff
- Entry fee: **20,000 Toman**.
- Each complete hour: **10,000 Toman**.
- If the parking duration is **more than 8 hours** (strictly greater than 8 hours), apply a 20% discount to the full subtotal (entry fee plus complete-hour charges).
- Incomplete hours are not charged. This implementation uses completed hours, consistent with the earlier exercise examples; confirm this interpretation with the instructor if needed.

## Date and time input
Both entry and exit use the 24-hour format:

```text
YYYY-MM-DD HH:MM
Example: 2026-12-19 14:30
```

Using a full date and time supports overnight and multi-day parking without guessing which day the exit belongs to.

## Menu
1. Register vehicle entry — enter the license plate and entry date/time.
2. Register vehicle exit — enter the license plate and exit date/time; the active record is closed and the bill is displayed.
3. Show parked vehicles — list all active records.
0. Exit.

An active license plate cannot be registered twice. Plate matching is case-insensitive.

## Examples
| Entry | Exit | Duration | Subtotal | Discount | Total |
|---|---|---:|---:|---:|---:|
| 2026-12-19 12:00 | 2026-12-19 13:00 | 1 hour | 30,000 | 0 | 30,000 |
| 2026-12-19 12:00 | 2026-12-19 14:00 | 2 hours | 40,000 | 0 | 40,000 |
| 2026-12-19 08:00 | 2026-12-19 16:00 | 8 hours | 100,000 | 0 | 100,000 |
| 2026-12-19 08:00 | 2026-12-19 16:01 | 8 hours + 1 minute | 100,000 | 20,000 | 80,000 |

## Run
From the repository root:

```bash
python src/parking.py
```

## Run tests
```bash
python -m pip install pytest
python -m pytest -q tests/test_parking.py
```

## Files
- `src/parking.py`: terminal menu, vehicle records, date/time validation, and fee calculation.
- `tests/test_parking.py`: tests for the tariff, strict discount threshold, date handling, and license-plate workflow.

## Limitation
Vehicle records are kept in memory only and are cleared when the program exits. Persistent storage is outside the scope of this exercise.
