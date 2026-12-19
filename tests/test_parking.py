import pytest

from src.parking import ParkingLot, calculate_fee


def test_entry_fee_and_one_complete_hour():
    fee = calculate_fee("2026-12-19 12:00", "2026-12-19 13:00")
    assert fee["complete_hours"] == 1
    assert fee["subtotal"] == 30_000
    assert fee["discount"] == 0
    assert fee["total"] == 30_000


def test_partial_hour_is_not_charged():
    assert calculate_fee("2026-12-19 12:00", "2026-12-19 13:30")["total"] == 30_000
    assert calculate_fee("2026-12-19 12:00", "2026-12-19 13:59")["total"] == 30_000


def test_two_complete_hours_cost_40000():
    fee = calculate_fee("2026-12-19 12:00", "2026-12-19 14:00")
    assert fee["subtotal"] == 40_000
    assert fee["total"] == 40_000


def test_exactly_eight_hours_does_not_get_discount():
    fee = calculate_fee("2026-12-19 08:00", "2026-12-19 16:00")
    assert fee["complete_hours"] == 8
    assert fee["subtotal"] == 100_000
    assert fee["discount"] == 0
    assert fee["total"] == 100_000


def test_more_than_eight_hours_gets_twenty_percent_discount():
    fee = calculate_fee("2026-12-19 08:00", "2026-12-19 16:01")
    assert fee["complete_hours"] == 8
    assert fee["subtotal"] == 100_000
    assert fee["discount"] == 20_000
    assert fee["total"] == 80_000


def test_multi_day_duration():
    fee = calculate_fee("2026-12-19 08:00", "2026-12-20 10:00")
    assert fee["minutes"] == 26 * 60
    assert fee["complete_hours"] == 26
    assert fee["subtotal"] == 280_000
    assert fee["discount"] == 56_000
    assert fee["total"] == 224_000


def test_checkout_uses_license_plate_and_closes_record():
    lot = ParkingLot()
    vehicle = lot.admit("ab-123-cd", "2026-12-19 12:00")
    assert vehicle.plate_number == "AB-123-CD"

    closed, fee = lot.checkout("AB-123-CD", "2026-12-19 13:00")
    assert closed.active is False
    assert fee["total"] == 30_000
    assert lot.find_active("AB-123-CD") is None


def test_duplicate_active_plate_is_rejected():
    lot = ParkingLot()
    lot.admit("AB-123-CD", "2026-12-19 12:00")
    with pytest.raises(ValueError, match="already registered"):
        lot.admit("ab-123-cd", "2026-12-19 13:00")


def test_plate_must_match_active_vehicle():
    lot = ParkingLot()
    lot.admit("AB-123-CD", "2026-12-19 12:00")
    with pytest.raises(ValueError, match="No active vehicle"):
        lot.checkout("XY-999-ZZ", "2026-12-19 13:00")


def test_exit_cannot_be_before_entry():
    with pytest.raises(ValueError, match="earlier than entry"):
        calculate_fee("2026-12-19 14:00", "2026-12-19 13:00")


def test_invalid_datetime_is_rejected():
    with pytest.raises(ValueError):
        calculate_fee("19-12-2026 12:00", "2026-12-19 13:00")


def test_empty_plate_is_rejected():
    lot = ParkingLot()
    with pytest.raises(ValueError, match="cannot be empty"):
        lot.admit("   ", "2026-12-19 12:00")
