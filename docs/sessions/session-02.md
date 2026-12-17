# جلسهٔ ۲ — شی‌گرایی، Enum، Interface و GitHub

**سرفصل رسمی:** OOP، Enumها، Interfaceها و اتصال پروژه به GitHub با Branch و Push.

## نگاشت Python
- کلاس و شیء: `class`
- مدل داده: `dataclass`
- Enum: ماژول `enum`
- قرارداد مشابه Interface: `abc.ABC`

در پروژه، `SensorReading` و `Assessment` مدل‌های دامنه‌اند؛ `SignalLevel` و `SensorType` مقادیر معتبر را محدود می‌کنند و `EventRepository` قرارداد ذخیره‌سازی است.

## گردش‌کار شاخه
```bash
git switch -c feature/domain-model
git status
git add src/
git commit -m "feat: add domain models"
git push -u origin feature/domain-model
```

## تحویل
توضیح تفاوت کلاس، نمونه و Enum؛ دلیل استفاده از قرارداد انتزاعی؛ ایجاد branch و push آن.

## پرسش مرور
1. چرا نوع محدود را با Enum مدل می‌کنیم؟
2. Interface چه کمکی به جداسازی پیاده‌سازی می‌کند؟
3. تفاوت branch و commit چیست؟
