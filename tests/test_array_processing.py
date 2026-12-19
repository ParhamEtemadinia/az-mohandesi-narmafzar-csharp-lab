import pytest

from src.array_processing import calculate_moving_averages


def test_calculates_overlapping_three_value_averages():
    assert calculate_moving_averages([1, 2, 3, 4]) == [2.0, 3.0]


def test_one_hundred_values_produce_ninety_eight_averages():
    values = list(range(100))
    averages = calculate_moving_averages(values)
    assert len(averages) == 98
    assert averages[0] == 1.0
    assert averages[-1] == 98.0


def test_rejects_fewer_than_three_values():
    with pytest.raises(ValueError):
        calculate_moving_averages([1, 2])
