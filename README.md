<div dir="rtl" align="right">

<div align="center">

<h1 dir="ltr" align="center">🧪 Software Engineering Lab</h1>

### آزمایشگاه مهندسی نرم‌افزار

**پروژهٔ محوری: سیستم کشف و اطفای حریق هوشمند**

<div dir="ltr" align="center">Smart Fire Detection & Suppression System</div>

پرهام اعتمادی‌نیا · مستندات و پیاده‌سازی آموزشی درس

[راهنمای رسمی استاد](https://github.com/rasoulzadeh/selab05q3-course) · [نقشهٔ ۱۰ جلسه](docs/course-roadmap.md) · [دفتر تمرین‌ها](docs/class-exercises.md)

</div>

---

## 👨‍🎓 اطلاعات درس

<table dir="rtl" align="center">
  <thead>
    <tr>
      <th align="right">مشخصات</th>
      <th align="right">اطلاعات</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right"><strong>عنوان فارسی درس</strong></td><td align="right">آزمایشگاه مهندسی نرم‌افزار</td></tr>
    <tr><td align="right"><strong>عنوان انگلیسی درس</strong></td><td align="center" dir="ltr">Software Engineering Lab</td></tr>
    <tr><td align="right"><strong>موضوع پروژه</strong></td><td align="right">سیستم کشف و اطفای حریق هوشمند</td></tr>
    <tr><td align="right"><strong>استاد</strong></td><td align="right">رسول‌زاده</td></tr>
    <tr><td align="right"><strong>دانشجو</strong></td><td align="right">پرهام اعتمادی‌نیا</td></tr>
  </tbody>
</table>

## 🎯 هدف مخزن

این مخزن مسیر انجام آزمایشگاه مهندسی نرم‌افزار را در قالب یک پروژهٔ پیوسته ثبت می‌کند. مفاهیم هر جلسه—از نیازمندی و UML تا معماری، کیفیت، تست، ذخیره‌سازی و CI—روی پروژهٔ **سیستم کشف و اطفای حریق هوشمند** تمرین می‌شوند. این موضوع با پروژه‌های مرتبط در مخازن درس مهندسی نرم‌افزار و سیستم‌های نهفته و بی‌درنگ یکسان است.

> **محدودهٔ ایمنی:** کد این مخزن یک شبیه‌سازی آموزشی و نرم‌افزاری است. به حسگر یا عملگر واقعی متصل نمی‌شود، فرمان فیزیکی صادر نمی‌کند و برای حفاظت از جان و اموال یا جایگزینی تجهیزات دارای تأییدیه طراحی نشده است.

## 🧰 پیش‌نیازهای اعلام‌شده در راهنمای استاد

راهنمای استاد همراه داشتن لپ‌تاپ در تمام جلسات را الزامی اعلام می‌کند و این ابزارها را معرفی می‌کند:

- **Visual Studio 2022–2026** با workload مربوط به `.NET desktop development` یا `.NET Web Development`.
- **گزینهٔ سبک‌تر:** VS Code به‌همراه .NET SDK 8/10 و افزونهٔ C# Dev Kit.
- **Git for Windows** و حساب کاربری فعال GitHub.
- **GitHub Desktop**؛ اختیاری اما مفید.

برای اجرای نسخهٔ Python این مخزن، Python 3.11 یا جدیدتر و یک ویرایشگر مانند VS Code کافی است. این نیازمندی Python جایگزین پیش‌نیازهای رسمی استاد برای تمرین C# نیست.

## 🧭 انطباق با راهنمای استاد

راهنمای رسمی استاد سرفصل‌های ۱ تا ۱۰ را با مثال‌ها و ابزارهای C#/.NET توضیح می‌دهد. بنا به درخواست دانشجو، مثال‌ها و تمرین‌های کدنویسی این نسخه با **Python** پیاده‌سازی می‌شوند؛ مفاهیم آموزشی هر جلسه حفظ می‌شوند، اما Python جایگزین رسمی C# در دستورالعمل استاد تلقی نمی‌شود. اگر برای ارزیابی، C# الزام شود، باید مطابق نظر استاد عمل شود.

## 📚 سرفصل جلسات آزمایشگاه

<table dir="rtl" align="center">
  <thead>
    <tr>
      <th align="right">جلسه</th>
      <th align="right">موضوع رسمی</th>
      <th align="right">خروجی این مخزن</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right">۰۱</td><td align="right">بوت‌کمپ زبان و Git محلی</td><td align="right">آشنایی با اجرای Python، ساختار پروژه و Git</td></tr>
    <tr><td align="right">۰۲</td><td align="right">OOP، Enum، Interface، Branch و Push</td><td align="right">مدل دامنه و قراردادهای انتزاعی Python</td></tr>
    <tr><td align="right">۰۳</td><td align="right">نیازمندی، User Story و Backlog</td><td align="right">نیازمندی‌ها و سناریوهای قابل پیگیری</td></tr>
    <tr><td align="right">۰۴</td><td align="right">Use Case و Sequence Diagram</td><td align="right">نمودارهای UML پروژه</td></tr>
    <tr><td align="right">۰۵</td><td align="right">معماری و تفکیک لایه‌ها</td><td align="right">ساختار domain/application/infrastructure/presentation</td></tr>
    <tr><td align="right">۰۶</td><td align="right">Clean Code، SOLID و Design Patterns</td><td align="right">بازبینی طراحی و جداسازی مسئولیت‌ها</td></tr>
    <tr><td align="right">۰۷</td><td align="right">Static Analysis و Code Review</td><td align="right">Ruff و چک‌لیست بازبینی</td></tr>
    <tr><td align="right">۰۸</td><td align="right">Unit Testing و TDD</td><td align="right">تست‌های خودکار با pytest</td></tr>
    <tr><td align="right">۰۹</td><td align="right">ذخیره‌سازی، Logging و CI/CD</td><td align="right">ذخیره‌سازی JSON، گزارش رویداد و GitHub Actions</td></tr>
    <tr><td align="right">۱۰</td><td align="right">مستندسازی و دفاع</td><td align="right">README، راهنمای اجرا و سناریوی ارائه</td></tr>
  </tbody>
</table>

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

## 🧪 تمرین‌های ترمینالی

تمرین‌های برنامه‌نویسی مطابق برگهٔ تمرین استاد با Python و در محیط ترمینال پیاده‌سازی شده‌اند. بازی مار و پارکینگ نیز در همین مخزن موجودند.

| Exercise | Program | Guide |
|---|---|---|
| 1. Array Processing | `src/array_processing.py` | [Guide](docs/project-array-processing.md) |
| 2. Network Packet Metadata Viewer | `src/network_packets.py` | [Guide](docs/project-network-packets.md) |
| 3. Snake Game | `src/snake_game.py` | [Guide](docs/project-mar.md) |
| 4. Password Checker | `src/password_checker.py` | [Guide](docs/project-password-checker.md) |
| 5. Number Guessing Game | `src/number_guessing.py` | [Guide](docs/project-number-guessing.md) |
| 6. Parking Lot Management | `src/parking.py` | [Guide](docs/project-parking.md) |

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
