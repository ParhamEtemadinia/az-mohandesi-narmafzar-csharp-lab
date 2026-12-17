<div align="center">

# 🧪 Software Engineering Lab

### آزمایشگاه مهندسی نرم‌افزار

**پروژهٔ محوری: سیستم کشف و اطفای حریق هوشمند**  
Smart Fire Detection & Suppression System

پرهام اعتمادی‌نیا · مستندات و پیاده‌سازی آموزشی درس

[راهنمای رسمی استاد](https://github.com/rasoulzadeh/selab05q3-course) · [نقشهٔ ۱۰ جلسه](docs/course-roadmap.md) · [دفتر تمرین‌ها](docs/class-exercises.md)

</div>

---

## 🎯 هدف مخزن

این مخزن مسیر انجام آزمایشگاه مهندسی نرم‌افزار را در قالب یک پروژهٔ پیوسته ثبت می‌کند. مفاهیم هر جلسه—از نیازمندی و UML تا معماری، کیفیت، تست، ذخیره‌سازی و CI—روی پروژهٔ **سیستم کشف و اطفای حریق هوشمند** تمرین می‌شوند. این موضوع با پروژه‌های مرتبط در مخازن درس مهندسی نرم‌افزار و سیستم‌های نهفته و بی‌درنگ یکسان است.

> **محدودهٔ ایمنی:** کد این مخزن یک شبیه‌سازی آموزشی و نرم‌افزاری است. به حسگر یا عملگر واقعی متصل نمی‌شود، فرمان فیزیکی صادر نمی‌کند و برای حفاظت از جان و اموال یا جایگزینی تجهیزات دارای تأییدیه طراحی نشده است.

## 🧰 پیش‌نیازهای اعلام‌شده در راهنمای استاد

راهنمای استاد همراه داشتن لپ‌تاپ در تمام جلسات را الزامی اعلام می‌کند و این ابزارها را معرفی می‌کند:

- Visual Studio 2022–2026 با workload مربوط به `.NET desktop development` یا `.NET Web Development`.
- گزینهٔ سبک‌تر: VS Code به‌همراه .NET SDK 8/10 و افزونهٔ C# Dev Kit.
- Git for Windows و حساب کاربری فعال GitHub.
- GitHub Desktop اختیاری اما مفید است.

برای اجرای نسخهٔ Python این مخزن، Python 3.11 یا جدیدتر و یک ویرایشگر مانند VS Code کافی است. این نیازمندی Python جایگزین پیش‌نیازهای رسمی استاد برای تمرین C# نیست.

## 🧭 انطباق با راهنمای استاد

راهنمای رسمی استاد سرفصل‌های ۱ تا ۱۰ را با مثال‌ها و ابزارهای C#/.NET توضیح می‌دهد. بنا به درخواست دانشجو، مثال‌ها و تمرین‌های کدنویسی این نسخه با **Python** پیاده‌سازی می‌شوند؛ مفاهیم آموزشی هر جلسه حفظ می‌شوند، اما Python جایگزین رسمی C# در دستورالعمل استاد تلقی نمی‌شود. اگر برای ارزیابی، C# الزام شود، باید مطابق نظر استاد عمل شود.

## 📚 سرفصل جلسات

| جلسه | موضوع رسمی | خروجی این مخزن |
|:---:|---|---|
| ۰۱ | بوت‌کمپ زبان و Git محلی | آشنایی با اجرای Python، ساختار پروژه و Git |
| ۰۲ | OOP، Enum، Interface، Branch و Push | مدل دامنه و قراردادهای انتزاعی Python |
| ۰۳ | نیازمندی، User Story و Backlog | نیازمندی‌ها و سناریوهای قابل پیگیری |
| ۰۴ | Use Case و Sequence Diagram | نمودارهای UML پروژه |
| ۰۵ | معماری و تفکیک لایه‌ها | ساختار domain/application/infrastructure/presentation |
| ۰۶ | Clean Code، SOLID و Design Patterns | بازبینی طراحی و جداسازی مسئولیت‌ها |
| ۰۷ | Static Analysis و Code Review | Ruff و چک‌لیست بازبینی |
| ۰۸ | Unit Testing و TDD | تست‌های خودکار با pytest |
| ۰۹ | ذخیره‌سازی، Logging و CI/CD | ذخیرهٔ JSON، گزارش رویداد و GitHub Actions |
| ۱۰ | مستندسازی و دفاع | README، راهنمای اجرا و سناریوی ارائه |

جزئیات هر جلسه در [docs/sessions](docs/sessions/) قرار دارد.

## 🐍 فناوری‌ها
- **Python 3.11+** — پیاده‌سازی آموزشی و شبیه‌سازی
- **pytest** — تست واحد
- **Ruff** — تحلیل ایستا و قالب‌بندی
- **JSON** — ذخیره‌سازی رویدادهای شبیه‌سازی
- **Git و GitHub** — مدیریت نسخه و مستندسازی
- **GitHub Actions** — بررسی خودکار

## 🗂️ ساختار مخزن
```text
.github/workflows/python-ci.yml
docs/sessions/
docs/architecture.md
src/fire_system/{domain,application,infrastructure,presentation}/
tests/
main.py
pyproject.toml
```

## ▶️ اجرا
ابتدا پروژه و ابزارهای توسعه را نصب کنید:
```bash
python -m pip install -e ".[dev]"
python main.py
pytest -q
ruff check .
```

## 📌 استاندارد ثبت پیشرفت

تغییرها باید کوچک، معنادار و قابل بازبینی باشند. تاریخچهٔ Git باید روند واقعی انجام کار را نشان دهد؛ تاریخ یا سابقهٔ ساختگی برای شبیه‌سازی تحویل هفتگی ایجاد نمی‌شود.

## 🔗 مخازن مرتبط
- [درس مهندسی نرم‌افزار — تحلیل و طراحی پروژه](https://github.com/ParhamEtemadinia/mohandesi-narmafzar)
- [سیستم‌های نهفته و بی‌درنگ — طراحی مفهومی](https://github.com/ParhamEtemadinia/EmbeddedsystemEhteragh)

## 🔗 منابع
- [مخزن رسمی درس استاد](https://github.com/rasoulzadeh/selab05q3-course)
- [نقشهٔ جلسات](docs/course-roadmap.md)
- [دفتر تکالیف](docs/class-exercises.md)
- [معماری پروژه](docs/architecture.md)
