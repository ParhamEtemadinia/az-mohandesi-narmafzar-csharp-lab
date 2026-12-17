# جلسهٔ ۴ — Use Case و Sequence Diagram

**سرفصل رسمی:** مدل‌سازی سناریوها با نمودارهای Use Case و Sequence.

## بازیگر و موارد کاربرد
بازیگر اصلی کاربر شبیه‌ساز است. موارد کاربرد: اجرای سناریو، مشاهدهٔ ارزیابی و ثبت رخداد.

## Use Case
```mermaid
flowchart LR
    U[کاربر شبیه‌ساز]
    UC1((اجرای سناریو))
    UC2((مشاهدهٔ ارزیابی))
    UC3((ثبت رخداد))
    U --> UC1
    U --> UC2
    UC1 --> UC2
    UC1 --> UC3
```

## Sequence
```mermaid
sequenceDiagram
    actor User as کاربر
    participant CLI
    participant App as Use Case
    participant Assessor
    participant Repo as JSON Repository
    User->>CLI: اجرای سناریو
    CLI->>App: run(readings)
    App->>Assessor: assess(readings)
    Assessor-->>App: Assessment
    App->>Repo: save(event)
    Repo-->>App: تأیید ذخیره
    App-->>CLI: نتیجه
    CLI-->>User: نمایش نتیجه
```

## سناریوهای جایگزین
- ورودی خالی: ارزیابی نامشخص
- دادهٔ نامعتبر: پیام خطای قابل فهم
- خطای ذخیره‌سازی: خطا نباید به‌عنوان ذخیرهٔ موفق گزارش شود

نمودارها باید با نام اجزا و پیام‌های واقعی برنامه سازگار بمانند.
