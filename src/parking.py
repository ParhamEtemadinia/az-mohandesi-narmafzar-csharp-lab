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
        raise ValueError("ساعت را با قالب ۲۴ ساعته HH:MM وارد کنید؛ مثل 12:40.") from exc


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
            raise ValueError("نام خودرو نمی‌تواند خالی باشد.")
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
            raise ValueError("خودروی فعالی با این نام و ساعت ورود پیدا نشد.")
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
    print("=== سیستم مدیریت پارکینگ ===")
    while True:
        print("\n۱) ورود خودرو\n۲) خروج خودرو\n۳) نمایش خودروهای داخل پارکینگ\n۰) خروج از برنامه")
        choice = input("انتخاب شما: ").strip()

        if choice == "1":
            entry = read_time("ساعت ورود (مثلاً 12:40): ")
            name = input("نام یا مدل خودرو: ").strip()
            try:
                vehicle = lot.admit(name, entry)
                print(f"خودرو ثبت شد | شناسه: {vehicle.vehicle_id} | {vehicle.name} | ورود: {vehicle.entry_time}")
            except ValueError as error:
                print(error)

        elif choice == "2":
            name = input("نام یا مدل خودرو: ").strip()
            entry = read_time("ساعت ورود خودرو: ")
            exit_ = read_time("ساعت خروج خودرو: ")
            try:
                vehicle, fee = lot.checkout(name, entry, exit_)
                print(f"شناسه خودرو: {vehicle.vehicle_id}")
                print(f"مدت توقف: {fee['minutes'] // 60} ساعت و {fee['minutes'] % 60} دقیقه")
                print(f"ساعت‌های کامل قابل محاسبه: {fee['complete_hours']}")
                print(f"مبلغ قبل از تخفیف: {fee['subtotal']:,} تومان")
                print(f"تخفیف: {fee['discount']:,} تومان")
                print(f"مبلغ نهایی: {fee['total']:,} تومان")
            except ValueError as error:
                print(error)

        elif choice == "3":
            active = [v for v in lot.vehicles if v.active]
            if not active:
                print("خودرویی در پارکینگ نیست.")
            else:
                for vehicle in active:
                    print(f"شناسه {vehicle.vehicle_id} | {vehicle.name} | ورود: {vehicle.entry_time}")

        elif choice == "0":
            print("برنامه بسته شد.")
            break
        else:
            print("گزینه نامعتبر است؛ دوباره تلاش کنید.")


if __name__ == "__main__":
    run()
