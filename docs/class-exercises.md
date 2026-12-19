# 🧪 دفتر تمرین‌های عملی — Python

پیاده‌سازی‌های برنامه‌نویسی این مخزن طبق درخواست دانشجو با Python انجام می‌شوند. راهنمای استاد C#/.NET را معرفی کرده است؛ در صورت الزام ارزیابی، این تفاوت باید با استاد تطبیق داده شود.

## تمرین‌های اعلام‌شده

| شماره | تمرین | فایل اجرا | مستندات | وضعیت |
|---:|---|---|---|---|
| ۱ | پردازش آرایه و میانگین متحرک سه‌تایی | `src/array_processing.py` | [راهنما](project-array-processing.md) | آماده |
| ۲ | نمایش فرادادهٔ ۱۰۰ بستهٔ شبکه | `src/network_packets.py` | [راهنما](project-network-packets.md) | آماده؛ نیازمند Scapy و مجوز Capture |
| ۳ | بازی مار | `src/snake_game.py` | [راهنما](project-mar.md) | آماده |
| ۴ | بررسی و تولید رمز عبور | `src/password_checker.py` | [راهنما](project-password-checker.md) | آماده |
| ۵ | بازی حدس اعداد | `src/number_guessing.py` | [راهنما](project-number-guessing.md) | آماده |
| ۶ | مدیریت پارکینگ | `src/parking.py` | [راهنما](project-parking.md) | پیاده‌سازی قبلی؛ نیازمند تطبیق با تعرفهٔ نسخهٔ جدید تمرین |

## تمرین‌های دیگر درس

| جلسه | تمرین | مسیر | وضعیت |
|---:|---|---|---|
| ۱ | اجرای نمونه و آشنایی با ساختار | `main.py` | آماده |
| ۲ | مدل دامنه، Enum و قرارداد مخزن | `src/fire_system/domain/` | آماده |
| ۳ | نیازمندی و User Story | `docs/sessions/session-03.md` | مستند |
| ۴ | Use Case و Sequence | `docs/sessions/session-04.md` | مستند |
| ۵ | معماری لایه‌ای | `src/fire_system/` | آماده |
| ۶ | Clean Code و SOLID | `src/fire_system/` | آماده |
| ۷ | تحلیل ایستا و بازبینی | `pyproject.toml` | پیکربندی‌شده |
| ۸ | تست واحد و TDD | `tests/` | آماده |
| ۹ | JSON، logging و CI | `src/fire_system/infrastructure/` و `.github/workflows/` | آماده |
| ۱۰ | مستندسازی و دفاع | `README.md` و `docs/` | آماده |

## اجرای تمرین‌ها

از ریشهٔ مخزن اجرا کنید:

```bash
python src/array_processing.py
python src/network_packets.py
python src/snake_game.py
python src/password_checker.py
python src/number_guessing.py
python src/parking.py
```

برای نصب ابزارهای توسعه و اجرای تست‌ها:

```bash
python -m pip install -e ".[dev]"
pytest -q
ruff check .
```

برای تمرین شبکه، Scapy در مجموعهٔ وابستگی‌های توسعه قرار دارد. نصب مستقل آن نیز با `python -m pip install -e ".[network]"` امکان‌پذیر است.

برای هر تمرین، هدف، فرض‌ها، فایل‌های پیاده‌سازی، فرمان اجرا، تست‌ها و محدودیت‌ها ثبت می‌شوند. خروجی فرضی به‌عنوان اجرای واقعی معرفی نمی‌شود.
