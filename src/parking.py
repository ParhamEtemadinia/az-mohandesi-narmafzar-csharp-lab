"""Terminal parking lot manager with hourly billing and long-stay discount."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta

ENTRY_FEE = 10_000
HOURLY_FEE = 20_000
DISCOUNT_THRESHOLD_MINUTES = 8 * 60
DISCOUNT_RATE = 0.20
TIME_FORMAT = "%H:%M"


def parse_time(value: str) -> datetime:
    """Parse a 24-hour HH:MM time."""
    try:
        return datetime.strptime(value.strip(), TIME_FORMAT)
    except ValueError as exc:
        raise ValueError("Enter the time in 24-hour HH:MM format, for example 12:40.") from exc


def calculate_fee(entry_time: str, exit_time: str) -> dict[str, int | float]:
    """Calculate parking fee; only complete hours are charged."""
    entry = parse_time(entry_time)
    exit_ = parse_time(exit_time)
    if exit_ < entry:
        exit_ += timedelta(days=1)

    minutes = int((exit_ - entry).total_seconds() // 60)
    complete_hours = minutes // 60
    subtotal = ENTRY_FEE + complete_hours * HOURLY_FEE
    discount = round(subtotal * DISCOUNT_RATE) if minutes >= DISCOUNT_THRESHOLD_MINUTES else 0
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
    entry_time: str
    active: bool = True


class ParkingLot:
    def __init__(self) -> None:
        self.vehicles: list[Vehicle] = []
        self.next_id = 1

    def admit(self, name: str, entry_time: str) -> Vehicle:
        parse_time(entry_time)
        vehicle = Vehicle(self.next_id, name.strip(), entry_time.strip())
        if not vehicle.name:
            raise ValueError("Vehicle name cannot be empty.")
        self.vehicles.append(vehicle)
        self.next_id += 1
        return vehicle

    def find_active(self, name: str, entry_time: str) -> Vehicle | None:
        return next(
            (v for v in self.vehicles
             if v.active and v.name.casefold() == name.strip().casefold()
             and v.entry_time == entry_time.strip()),
            None,
        )

    def checkout(self, name: str, entry_time: str, exit_time: str) -> tuple[Vehicle, dict[str, int | float]]:
        vehicle = self.find_active(name, entry_time)
        if vehicle is None:
            raise ValueError("No active vehicle found with this name and entry time.")
        fee = calculate_fee(entry_time, exit_time)
        vehicle.active = False
        return vehicle, fee


def read_time(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        try:
            parse_time(value)
            return value
        except ValueError as error:
            print(error)


def run() -> None:
    lot = ParkingLot()
    print("=== Parking Lot Management System ===")
    while True:
        print("\n1) Check in a vehicle\n2) Check out a vehicle\n3) Show parked vehicles\n0) Exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            entry = read_time("Entry time (e.g. 12:40): ")
            name = input("Vehicle name or model: ").strip()
            try:
                vehicle = lot.admit(name, entry)
                print(f"Vehicle checked in | ID: {vehicle.vehicle_id} | {vehicle.name} | Entry: {vehicle.entry_time}")
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("Vehicle name or model: ").strip()
            entry = read_time("Vehicle entry time: ")
            exit_ = read_time("Vehicle exit time: ")
            try:
                vehicle, fee = lot.checkout(name, entry, exit_)
                print(f"Vehicle ID: {vehicle.vehicle_id}")
                print(f"Parking duration: {fee['minutes'] // 60} hours and {fee['minutes'] % 60} minutes")
                print(f"Billable complete hours: {fee['complete_hours']}")
                print(f"Subtotal: {fee['subtotal']:,} Toman")
                print(f"Discount: {fee['discount']:,} Toman")
                print(f"Total: {fee['total']:,} Toman")
            except ValueError as error:
                print(error)

        elif choice == "3":
            active = [v for v in lot.vehicles if v.active]
            if not active:
                print("No vehicles are currently parked.")
            else:
                for vehicle in active:
                    print(f"ID {vehicle.vehicle_id} | {vehicle.name} | Entry: {vehicle.entry_time}")

        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    run()
