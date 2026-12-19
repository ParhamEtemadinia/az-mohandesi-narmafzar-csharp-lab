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
            "Tarikh va saat ra be shekl-e YYYY-MM-DD HH:MM vared konid; mesal: 2026-12-19 14:30."
        ) from exc


def calculate_fee(entry_datetime: str, exit_datetime: str) -> dict[str, int | float]:
    """Calculate parking fee; only complete hours are charged."""
    entry = parse_datetime(entry_datetime)
    exit_ = parse_datetime(exit_datetime)
    if exit_ < entry:
        raise ValueError("Tarikh va saat-e khorooj nemitavanad ghabl az tarikh va saat-e vorood bashad.")

    daghighe = int((exit_ - entry).total_seconds() // 60)
    complete_hours = daghighe // 60
    subtotal = ENTRY_FEE + complete_hours * HOURLY_FEE
    discount = round(subtotal * DISCOUNT_RATE) if daghighe > DISCOUNT_THRESHOLD_MINUTES else 0
    return {
        "minutes": daghighe,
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
            raise ValueError("Nam ya model-e khodro nemitavanad khali bashad.")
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
            raise ValueError("Hich khodro-ye fa'ali ba in nam/model va tarikh-saat-e vorood peyda nashod.")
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
    print("=== System-e Modiriat-e Park-e Khodro ===")
    print(f"Hazine-ye vorood: {ENTRY_FEE:,} Toman")
    print(f"Hazine-ye har saat-e kamel: {HOURLY_FEE:,} Toman")
    print("Agar moddat-e park bishtar az 8 saat bashad, 20 darsad takhfif emal mishavad.")

    while True:
        print(
            "\n1) Vorood-e khodro"
            "\n2) Khorooj-e khodro"
            "\n3) Namayesh-e khodro-haye park-shode"
            "\n0) Khorooj"
        )
        choice = input("Entekhab-e shoma: ").strip()

        if choice == "1":
            name = input("Nam ya model-e khodro: ").strip()
            entry = read_datetime("Tarikh va saat-e vorood (YYYY-MM-DD HH:MM): ")
            try:
                vehicle = lot.admit(name, entry)
                print(
                    f"Khodro sabt shod | ID: {vehicle.vehicle_id}"
                    f" | {vehicle.name} | Vorood: {vehicle.entry_datetime}"
                )
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("Nam ya model-e khodro: ").strip()
            entry = read_datetime("Tarikh va saat-e vorood (YYYY-MM-DD HH:MM): ")
            exit_ = read_datetime("Tarikh va saat-e khorooj (YYYY-MM-DD HH:MM): ")
            try:
                vehicle, fee = lot.checkout(name, entry, exit_)
                print(f"ID-ye khodro: {vehicle.vehicle_id}")
                print(f"Khodro: {vehicle.name}")
                print(f"Vorood: {vehicle.entry_datetime}")
                print(f"Khorooj: {exit_.strip()}")
                print(f"Moddat-e park: {fee['minutes'] // 60} saat va {fee['minutes'] % 60} daghighe")
                print(f"Saat-haye kamel-e ghabele pardakht: {fee['complete_hours']}")
                print(f"Mablagh-e avaliye: {fee['subtotal']:,} Toman")
                print(f"Takhfif: {fee['discount']:,} Toman")
                print(f"Mablagh-e nahayi: {fee['total']:,} Toman")
            except ValueError as error:
                print(error)

        elif choice == "3":
            active = [vehicle for vehicle in lot.vehicles if vehicle.active]
            if not active:
                print("Hich khodro-i dar hale hazer park nashode ast.")
            else:
                print("\n=== Khodro-haye Park-shode-ye Feli ===")
                for vehicle in active:
                    print(
                        f"ID: {vehicle.vehicle_id} | {vehicle.name}"
                        f" | Vorood: {vehicle.entry_datetime}"
                    )

        elif choice == "0":
            print("Barname baste shod.")
            break
        else:
            print(" gozine-ye namotabar. Lotfan dobare talash konid.")


if __name__ == "__main__":
    run()
