"""Terminal parking lot manager matching Software Engineering Lab Exercise 6."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

ENTRY_FEE = 20_000
HOURLY_FEE = 10_000
DISCOUNT_THRESHOLD_MINUTES = 8 * 60
DISCOUNT_RATE = 0.20
DATETIME_FORMAT = "%Y-%m-%d %H:%M"


def parse_datetime(value: str) -> datetime:
    """Parse a date and time in YYYY-MM-DD HH:MM format."""
    try:
        return datetime.strptime(value.strip(), DATETIME_FORMAT)
    except ValueError as exc:
        raise ValueError(
            "Enter date and time as YYYY-MM-DD HH:MM, for example 2026-12-19 14:30."
        ) from exc


def calculate_fee(entry_datetime: str, exit_datetime: str) -> dict[str, int | float]:
    """Calculate parking fee using complete hours and a discount after 8 hours."""
    entry = parse_datetime(entry_datetime)
    exit_ = parse_datetime(exit_datetime)
    if exit_ < entry:
        raise ValueError("Exit date and time cannot be earlier than entry date and time.")

    minutes = int((exit_ - entry).total_seconds() // 60)
    complete_hours = minutes // 60
    subtotal = ENTRY_FEE + complete_hours * HOURLY_FEE
    discount = (
        round(subtotal * DISCOUNT_RATE)
        if minutes > DISCOUNT_THRESHOLD_MINUTES
        else 0
    )
    return {
        "minutes": minutes,
        "complete_hours": complete_hours,
        "subtotal": subtotal,
        "discount": discount,
        "total": subtotal - discount,
    }


@dataclass
class Vehicle:
    vehicle_id: int
    plate_number: str
    entry_datetime: str
    active: bool = True


class ParkingLot:
    """Keep active vehicle records in memory while the program is running."""

    def __init__(self) -> None:
        self.vehicles: list[Vehicle] = []
        self.next_id = 1

    def admit(self, plate_number: str, entry_datetime: str) -> Vehicle:
        """Register a vehicle by plate number and entry date/time."""
        plate = plate_number.strip().upper()
        if not plate:
            raise ValueError("License plate cannot be empty.")
        parse_datetime(entry_datetime)

        if any(v.active and v.plate_number == plate for v in self.vehicles):
            raise ValueError("This license plate is already registered in the parking lot.")

        vehicle = Vehicle(self.next_id, plate, entry_datetime.strip())
        self.vehicles.append(vehicle)
        self.next_id += 1
        return vehicle

    def find_active(self, plate_number: str) -> Vehicle | None:
        """Find an active vehicle by its license plate."""
        plate = plate_number.strip().upper()
        return next(
            (vehicle for vehicle in self.vehicles
             if vehicle.active and vehicle.plate_number == plate),
            None,
        )

    def checkout(
        self, plate_number: str, exit_datetime: str
    ) -> tuple[Vehicle, dict[str, int | float]]:
        """Check out a vehicle and return its fee breakdown."""
        vehicle = self.find_active(plate_number)
        if vehicle is None:
            raise ValueError("No active vehicle found with this license plate.")

        fee = calculate_fee(vehicle.entry_datetime, exit_datetime)
        vehicle.active = False
        return vehicle, fee


def read_datetime(prompt: str) -> str:
    """Read and validate a date/time value from the terminal."""
    while True:
        value = input(prompt).strip()
        try:
            parse_datetime(value)
            return value
        except ValueError as error:
            print(error)


def run() -> None:
    lot = ParkingLot()
    print("=== Parking Lot Management System ===")
    print(f"Entry fee: {ENTRY_FEE:,} Toman")
    print(f"Hourly fee: {HOURLY_FEE:,} Toman")
    print("A 20% discount applies when parking duration is more than 8 hours.")

    while True:
        print(
            "\n1) Register vehicle entry"
            "\n2) Register vehicle exit"
            "\n3) Show parked vehicles"
            "\n0) Exit"
        )
        choice = input("Your choice: ").strip()

        if choice == "1":
            plate = input("License plate number: ").strip()
            entry = read_datetime("Entry date and time (YYYY-MM-DD HH:MM): ")
            try:
                vehicle = lot.admit(plate, entry)
                print(
                    f"Vehicle registered | ID: {vehicle.vehicle_id}"
                    f" | Plate: {vehicle.plate_number}"
                    f" | Entry: {vehicle.entry_datetime}"
                )
            except ValueError as error:
                print(error)

        elif choice == "2":
            plate = input("License plate number: ").strip()
            exit_ = read_datetime("Exit date and time (YYYY-MM-DD HH:MM): ")
            try:
                vehicle, fee = lot.checkout(plate, exit_)
                hours, minutes = divmod(int(fee["minutes"]), 60)
                print(f"Vehicle ID: {vehicle.vehicle_id}")
                print(f"License plate: {vehicle.plate_number}")
                print(f"Entry date and time: {vehicle.entry_datetime}")
                print(f"Exit date and time: {exit_.strip()}")
                print(f"Parking duration: {hours} hours and {minutes} minutes")
                print(f"Billable complete hours: {fee['complete_hours']}")
                print(f"Subtotal: {fee['subtotal']:,} Toman")
                print(f"Discount: {fee['discount']:,} Toman")
                print(f"Total: {fee['total']:,} Toman")
            except ValueError as error:
                print(error)

        elif choice == "3":
            active = [vehicle for vehicle in lot.vehicles if vehicle.active]
            if not active:
                print("No vehicles are currently parked.")
            else:
                print("\n=== Currently Parked Vehicles ===")
                for vehicle in active:
                    print(
                        f"ID: {vehicle.vehicle_id} | Plate: {vehicle.plate_number}"
                        f" | Entry: {vehicle.entry_datetime}"
                    )

        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    run()
