# 🐍 دفتر تمرین‌های عملی — Python

پیاده‌سازی‌های برنامه‌نویسی این مخزن طبق درخواست دانشجو با Python انجام می‌شوند. راهنمای استاد C#/.NET را معرفی کرده است؛ در صورت الزام ارزیابی، این تفاوت باید با استاد تطبیق داده شود.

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
| — | [پروژه مار](project-mar.md) | `src/snake_game.py` | آماده |
| — | [پروژه پارکینگ](project-parking.md) | `src/parking.py` | آماده |

## اجرای پروژه

```bash
python main.py
python -m pip install -e ".[dev]"
pytest -q
ruff check .
```

برای هر تمرین، هدف، فرض‌ها، فایل‌های پیاده‌سازی، فرمان اجرا، خروجی واقعی، تست‌ها و محدودیت‌ها ثبت می‌شوند. خروجی فرضی به‌عنوان اجرای واقعی معرفی نمی‌شود.
