import pytest

from src.parking import ParkingLot, calculate_fee


def test_one_complete_hour_costs_30000():
    fee = calculate_fee("12:00", "13:00")
    assert fee["complete_hours"] == 1
    assert fee["subtotal"] == 30_000
    assert fee["total"] == 30_000


def test_partial_hour_is_not_charged():
    assert calculate_fee("12:00", "13:30")["total"] == 30_000
    assert calculate_fee("12:00", "13:59")["total"] == 30_000


def test_two_complete_hours_cost_50000():
    assert calculate_fee("12:00", "14:00")["total"] == 50_000


def test_discount_starts_at_exactly_eight_hours():
    fee = calculate_fee("08:00", "16:00")
    assert fee["subtotal"] == 170_000
    assert fee["discount"] == 34_000
    assert fee["total"] == 136_000


def test_no_discount_before_eight_hours():
    assert calculate_fee("08:00", "15:59")["discount"] == 0


def test_overnight_parking():
    fee = calculate_fee("23:00", "01:00")
    assert fee["minutes"] == 120
    assert fee["total"] == 50_000


def test_vehicle_ids_are_sequential_and_checkout_closes_record():
    lot = ParkingLot()
    first = lot.admit("Pride", "12:00")
    second = lot.admit("Peugeot 206", "12:40")
    assert (first.vehicle_id, second.vehicle_id) == (1, 2)
    closed, fee = lot.checkout("Pride", "12:00", "13:00")
    assert closed.active is False
    assert fee["total"] == 30_000
    assert lot.find_active("Pride", "12:00") is None


def test_invalid_time_is_rejected():
    with pytest.raises(ValueError):
        calculate_fee("25:00", "26:00")
