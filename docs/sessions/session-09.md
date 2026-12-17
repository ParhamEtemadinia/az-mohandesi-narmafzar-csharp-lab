# جلسهٔ ۹ — ذخیره‌سازی، Logging و CI/CD

**سرفصل رسمی:** ذخیره‌سازی داده، لاگ‌گیری و GitHub Actions.

- رخدادهای شبیه‌سازی در فایل JSON ذخیره می‌شوند.
- ماژول استاندارد `logging` رویدادهای اجرای برنامه را ثبت می‌کند.
- Workflow در `.github/workflows/python-ci.yml` با push و pull request اجرا می‌شود.
- CI ابزار Ruff و تست‌های pytest را اجرا می‌کند.

## اجرای محلی
```bash
python -m pip install -e ".[dev]"
ruff check .
pytest -q
```

این ذخیره‌سازی نمونه‌ای آموزشی است و برای داده‌های حساس یا سامانهٔ عملیاتی طراحی نشده است.
