# Exercise 1 — Random Array and Moving Averages

## Goal
Create an array of 100 random integers. Build a second array containing the average of every overlapping group of three consecutive values.

For 100 input values, the output array contains 98 averages:
- Input indexes 0–2 produce output 0.
- Input indexes 1–3 produce output 1.
- The process continues until the final three values.

## Run
From the repository root:

```bash
python src/array_processing.py
```

## Implementation
- `src/array_processing.py`: random array generation and moving-average calculation.
- `tests/test_array_processing.py`: deterministic unit tests.

The random values are between 1 and 100. Averages are displayed with two decimal places.
