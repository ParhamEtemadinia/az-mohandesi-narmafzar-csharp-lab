"""Terminal parking lot manager with vehicle models and date-time billing."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

ENTRY_FEE = 20_000
HOURLY_FEE = 10_000
DISCOUNT_THRESHOLD_MINUTES = 8 * 60
DISCOUNT_RATE = 0.20
DATETIME_FORMAT = "%Y-%m-%d %H:%M"


def parse_datetime(value: str) -> datetime:
    """Parse a date and time together in YYYY-MM-DD HH:MM format."""
    try:
        return datetime.strptime(value.strip(), DATETIME_FORMAT)
    except ValueError as exc:
        raise ValueError(
            "Enter date and time as YYYY-MM-DD HH:MM, for example 2026-12-19 14:30."
        ) from exc


def calculate_fee(entry_datetime: str, exit_datetime: str) -> dict[str, int | float]:
    """Calculate parking fee; only complete hours are charged."""
    entry = parse_datetime(entry_datetime)
    exit_ = parse_datetime(exit_datetime)
    if exit_ < entry:
        raise ValueError("Exit date and time cannot be earlier than entry date and time.")

    minutes = int((exit_ - entry).total_seconds() // 60)
    complete_hours = minutes // 60
    subtotal = ENTRY_FEE + complete_hours * HOURLY_FEE
    discount = round(subtotal * DISCOUNT_RATE) if minutes > DISCOUNT_THRESHOLD_MINUTES else 0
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
    name: str
    entry_datetime: str
    active: bool = True


class ParkingLot:
    """Manage vehicle records by name/model and their entry date-time."""

    def __init__(self) -> None:
        self.vehicles: list[Vehicle] = []
        self.next_id = 1

    def admit(self, name: str, entry_datetime: str) -> Vehicle:
        parse_datetime(entry_datetime)
        vehicle_name = name.strip()
        if not vehicle_name:
            raise ValueError("Vehicle name or model cannot be empty.")
        vehicle = Vehicle(self.next_id, vehicle_name, entry_datetime.strip())
        self.vehicles.append(vehicle)
        self.next_id += 1
        return vehicle

    def find_active(self, name: str, entry_datetime: str) -> Vehicle | None:
        return next(
            (
                vehicle for vehicle in self.vehicles
                if vehicle.active
                and vehicle.name.casefold() == name.strip().casefold()
                and vehicle.entry_datetime == entry_datetime.strip()
            ),
            None,
        )

    def checkout(
        self, name: str, entry_datetime: str, exit_datetime: str
    ) -> tuple[Vehicle, dict[str, int | float]]:
        vehicle = self.find_active(name, entry_datetime)
        if vehicle is None:
            raise ValueError("No active vehicle found with this name/model and entry date-time.")
        fee = calculate_fee(entry_datetime, exit_datetime)
        vehicle.active = False
        return vehicle, fee


def read_datetime(prompt: str) -> str:
    """Read and validate a combined date and time."""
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
    print(f"Each complete hour: {HOURLY_FEE:,} Toman")
    print("A 20% discount applies when parking duration is more than 8 hours.")

    while True:
        print(
            "\n1) Vehicle entry"
            "\n2) Vehicle exit"
            "\n3) Show parked vehicles"
            "\n0) Exit"
        )
        choice = input("Your choice: ").strip()

        if choice == "1":
            name = input("Vehicle name or model: ").strip()
            entry = read_datetime("Entry date and time (YYYY-MM-DD HH:MM): ")
            try:
                vehicle = lot.admit(name, entry)
                print(
                    f"Vehicle registered | ID: {vehicle.vehicle_id}"
                    f" | {vehicle.name} | Entry: {vehicle.entry_datetime}"
                )
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("Vehicle name or model: ").strip()
            entry = read_datetime("Entry date and time (YYYY-MM-DD HH:MM): ")
            exit_ = read_datetime("Exit date and time (YYYY-MM-DD HH:MM): ")
            try:
                vehicle, fee = lot.checkout(name, entry, exit_)
                print(f"Vehicle ID: {vehicle.vehicle_id}")
                print(f"Vehicle: {vehicle.name}")
                print(f"Entry: {vehicle.entry_datetime}")
                print(f"Exit: {exit_.strip()}")
                print(f"Parking duration: {fee['minutes'] // 60} hours and {fee['minutes'] % 60} minutes")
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
                        f"ID: {vehicle.vehicle_id} | {vehicle.name}"
                        f" | Entry: {vehicle.entry_datetime}"
                    )

        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    run()
