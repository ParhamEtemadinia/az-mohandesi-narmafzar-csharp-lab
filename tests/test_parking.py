import pytest

from src.parking import ParkingLot, calculate_fee


def test_one_complete_hour_costs_30000():
    fee = calculate_fee("2026-12-19 12:00", "2026-12-19 13:00")
    assert fee["complete_hours"] == 1
    assert fee["total"] == 30_000


def test_partial_hour_is_not_charged():
    assert calculate_fee("2026-12-19 12:00", "2026-12-19 13:30")["total"] == 30_000
    assert calculate_fee("2026-12-19 12:00", "2026-12-19 13:59")["total"] == 30_000


def test_two_complete_hours_cost_40000():
    assert calculate_fee("2026-12-19 12:00", "2026-12-19 14:00")["total"] == 40_000


def test_exactly_eight_hours_has_no_discount():
    fee = calculate_fee("2026-12-19 08:00", "2026-12-19 16:00")
    assert fee["subtotal"] == 100_000
    assert fee["discount"] == 0
    assert fee["total"] == 100_000


def test_more_than_eight_hours_gets_twenty_percent_discount():
    fee = calculate_fee("2026-12-19 08:00", "2026-12-19 16:01")
    assert fee["subtotal"] == 100_000
    assert fee["discount"] == 20_000
    assert fee["total"] == 80_000


def test_overnight_and_date_change():
    fee = calculate_fee("2026-12-19 23:00", "2026-12-20 01:00")
    assert fee["minutes"] == 120
    assert fee["total"] == 40_000


def test_vehicle_models_and_sequential_ids_are_preserved():
    lot = ParkingLot()
    first = lot.admit("Pride", "2026-12-19 12:00")
    second = lot.admit("Peugeot 206", "2026-12-19 12:40")
    assert (first.vehicle_id, second.vehicle_id) == (1, 2)
    assert first.name == "Pride"
    assert second.name == "Peugeot 206"


def test_checkout_by_vehicle_name_and_entry_datetime():
    lot = ParkingLot()
    vehicle = lot.admit("Peugeot 206", "2026-12-19 12:00")
    closed, fee = lot.checkout(
        "Peugeot 206", "2026-12-19 12:00", "2026-12-19 13:00"
    )
    assert closed.vehicle_id == vehicle.vehicle_id
    assert closed.active is False
    assert fee["total"] == 30_000
    assert lot.find_active("Peugeot 206", "2026-12-19 12:00") is None


def test_invalid_datetime_is_rejected():
    with pytest.raises(ValueError):
        calculate_fee("2026-12-19 25:00", "2026-12-19 26:00")


def test_exit_cannot_be_before_entry():
    with pytest.raises(ValueError, match="earlier than entry"):
        calculate_fee("2026-12-19 14:00", "2026-12-19 13:00")


def test_empty_vehicle_name_is_rejected():
    lot = ParkingLot()
    with pytest.raises(ValueError, match="cannot be empty"):
        lot.admit("  ", "2026-12-19 12:00")


def test_entry_datetime_must_match_for_checkout():
    lot = ParkingLot()
    lot.admit("Pride", "2026-12-19 12:00")
    with pytest.raises(ValueError, match="No active vehicle"):
        lot.checkout("Pride", "2026-12-19 12:01", "2026-12-19 13:00")
