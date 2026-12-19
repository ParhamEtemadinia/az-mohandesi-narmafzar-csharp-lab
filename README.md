<div dir="rtl" align="right">

<div align="center">

<h1 dir="ltr" align="left">🧪 Software Engineering Lab</h1>

### آزمایشگاه مهندسی نرم‌افزار

**پروژهٔ محوری: سیستم کشف و اطفای حریق هوشمند**  
<div dir="ltr" align="left">Smart Fire Detection & Suppression System</div>

پرهام اعتمادی‌نیا · مستندات و پیاده‌سازی آموزشی درس

[راهنمای رسمی استاد](https://github.com/rasoulzadeh/selab05q3-course) · [نقشهٔ ۱۰ جلسه](docs/course-roadmap.md) · [دفتر تمرین‌ها](docs/class-exercises.md)

</div>

---

## 👨‍🎓 اطلاعات درس

<div align="center">
<table dir="rtl" align="center">
<thead><tr><th dir="rtl" align="right">مشخصات</th><th dir="rtl" align="right">اطلاعات</th></tr></thead>
<tbody>
<tr><td dir="rtl" align="right"><strong>عنوان فارسی درس</strong></td><td dir="rtl" align="right">آزمایشگاه مهندسی نرم‌افزار</td></tr>
<tr><td dir="rtl" align="right"><strong>عنوان انگلیسی درس</strong></td><td dir="ltr" align="left">Software Engineering Lab</td></tr>
<tr><td dir="rtl" align="right"><strong>موضوع پروژه</strong></td><td dir="rtl" align="right">سیستم کشف و اطفای حریق هوشمند</td></tr>
<tr><td dir="rtl" align="right"><strong>استاد</strong></td><td dir="rtl" align="right">رسول‌زاده</td></tr>
<tr><td dir="rtl" align="right"><strong>دانشجو</strong></td><td dir="rtl" align="right">پرهام اعتمادی‌نیا</td></tr>
</tbody></table>
</div>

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

<div align="center">
<table dir="rtl" align="center">
<thead><tr><th dir="rtl" align="right">جلسه</th><th dir="rtl" align="right">موضوع رسمی</th><th dir="rtl" align="right">خروجی این مخزن</th></tr></thead>
<tbody>
<tr><td dir="rtl" align="right">۰۱</td><td dir="rtl" align="right">بوت‌کمپ زبان و Git محلی</td><td dir="rtl" align="right">آشنایی با اجرای Python، ساختار پروژه و Git</td></tr>
<tr><td dir="rtl" align="right">۰۲</td><td dir="rtl" align="right">OOP، Enum، Interface، Branch و Push</td><td dir="rtl" align="right">مدل دامنه و قراردادهای انتزاعی Python</td></tr>
<tr><td dir="rtl" align="right">۰۳</td><td dir="rtl" align="right">نیازمندی، User Story و Backlog</td><td dir="rtl" align="right">نیازمندی‌ها و سناریوهای قابل پیگیری</td></tr>
<tr><td dir="rtl" align="right">۰۴</td><td dir="rtl" align="right">Use Case و Sequence Diagram</td><td dir="rtl" align="right">نمودارهای UML پروژه</td></tr>
<tr><td dir="rtl" align="right">۰۵</td><td dir="rtl" align="right">معماری و تفکیک لایه‌ها</td><td dir="rtl" align="right">ساختار domain/application/infrastructure/presentation</td></tr>
<tr><td dir="rtl" align="right">۰۶</td><td dir="rtl" align="right">Clean Code، SOLID و Design Patterns</td><td dir="rtl" align="right">بازبینی طراحی و جداسازی مسئولیت‌ها</td></tr>
<tr><td dir="rtl" align="right">۰۷</td><td dir="rtl" align="right">Static Analysis و Code Review</td><td dir="rtl" align="right">Ruff و چک‌لیست بازبینی</td></tr>
<tr><td dir="rtl" align="right">۰۸</td><td dir="rtl" align="right">Unit Testing و TDD</td><td dir="rtl" align="right">تست‌های خودکار با pytest</td></tr>
<tr><td dir="rtl" align="right">۰۹</td><td dir="rtl" align="right">ذخیره‌سازی، Logging و CI/CD</td><td dir="rtl" align="right">ذخیرهٔ JSON، گزارش رویداد و GitHub Actions</td></tr>
<tr><td dir="rtl" align="right">۱۰</td><td dir="rtl" align="right">مستندسازی و دفاع</td><td dir="rtl" align="right">README، راهنمای اجرا و سناریوی ارائه</td></tr>
</tbody></table>
</div>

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
<div dir="ltr" align="left">.github/workflows/python-ci.yml</div>
<div dir="ltr" align="left">docs/sessions/</div>
<div dir="ltr" align="left">docs/architecture.md</div>
<div dir="ltr" align="left">src/fire_system/{domain,application,infrastructure,presentation}/</div>
<div dir="ltr" align="left">tests/</div>
<div dir="ltr" align="left">main.py</div>
<div dir="ltr" align="left">pyproject.toml</div>
```

## ▶️ اجرا
ابتدا پروژه و ابزارهای توسعه را نصب کنید:
```bash
<div dir="ltr" align="left">python -m pip install -e ".[dev]"</div>
<div dir="ltr" align="left">python main.py</div>
<div dir="ltr" align="left">pytest -q</div>
<div dir="ltr" align="left">ruff check .</div>
```

## 🧪 تمرین‌های ترمینالی

تمرین‌های برنامه‌نویسی مطابق برگهٔ تمرین استاد با Python و در محیط ترمینال پیاده‌سازی شده‌اند. بازی مار و پارکینگ نیز در همین مخزن موجودند.

| تمرین | فایل اجرا | راهنما |
|---|---|---|
| ۱. پردازش آرایه | `src/array_processing.py` | [توضیحات](docs/project-array-processing.md) |
| ۲. نمایش بسته‌های شبکه | `src/network_packets.py` | [توضیحات و پیش‌نیاز Scapy](docs/project-network-packets.md) |
| ۳. بازی مار | `src/snake_game.py` | [توضیحات](docs/project-mar.md) |
| ۴. بررسی رمز عبور | `src/password_checker.py` | [توضیحات](docs/project-password-checker.md) |
| ۵. بازی حدس اعداد | `src/number_guessing.py` | [توضیحات](docs/project-number-guessing.md) |
| ۶. پارکینگ | `src/parking.py` | [توضیحات](docs/project-parking.md) |

اجرای نمونه‌ها از ریشهٔ مخزن:

```bash
python src/array_processing.py
python src/network_packets.py
python src/password_checker.py
python src/number_guessing.py
```

برای اجرای تست‌ها: `pytest -q`. تمرین شبکه برای Capture به Scapy و مجوزهای لازم سیستم‌عامل نیاز دارد.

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

</div>
