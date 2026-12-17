# جلسهٔ ۵ — معماری نرم‌افزار و تفکیک لایه‌ها

**سرفصل رسمی:** معماری نرم‌افزار، جداسازی لایه‌ها و Clean Architecture در .NET.

| مفهوم | مسیر Python |
|---|---|
| Domain | `src/fire_system/domain/` |
| Application | `src/fire_system/application/` |
| Infrastructure | `src/fire_system/infrastructure/` |
| Presentation | `src/fire_system/presentation/` |

## قواعد وابستگی
- Domain فقط مدل‌ها و منطق اصلی را نگه می‌دارد.
- Application سناریوها را هماهنگ می‌کند.
- Infrastructure جزئیات ذخیره‌سازی را پیاده می‌کند.
- Presentation ورودی و خروجی ترمینال را مدیریت می‌کند.
- منطق دامنه نباید مستقیماً فایل JSON یا CLI را بشناسد.

```mermaid
flowchart TB
    P[Presentation] --> A[Application]
    I[Infrastructure] --> A
    A --> D[Domain]
    I -. implements contract .-> D
```

**تحویل:** اجرای نمونه از `main.py`، توضیح مسئولیت لایه‌ها و اینکه چرا ارزیاب وضعیت به جزئیات ذخیره‌سازی وابسته نیست.
