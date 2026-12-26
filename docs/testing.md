# آزمون MiniOrder با pytest

اگر در شرط موجودی علامت مساوی را حذف کنیم، خرید آخرین واحد کالا رد می‌شود. برای تشخیص این خطا آزمون واحد کافی است. برای بررسی کد HTTP و پاسخ JSON باید مسیر API را هم آزمایش کنیم.

## اجرای آزمایش در ویندوز

از ریشه پروژه با Python 3.11 یا جدیدتر دستورهای زیر را در PowerShell اجرا کنید.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m pytest tests/test_orders.py::test_enough_stock -v
.\.venv\Scripts\python.exe -m pytest -k "stock" -v
```

گزینه اول خروجی خلاصه می‌دهد. دستور بعدی فقط یک تابع را اجرا می‌کند و دستور آخر آزمون‌هایی را انتخاب می‌کند که نامشان شامل stock است. برای توقف در اولین شکست، گزینه `-x` را اضافه کنید. pytest فایل‌هایی مانند `test_api.py` و تابع‌های دارای پیشوند `test_` را پیدا می‌کند. اگر شرط assert برقرار نباشد، مقدار مورد انتظار و واقعی را مقایسه کنید.

## شش آزمون موجود

| تابع | رفتاری که بررسی می‌شود |
|---|---|
| test_home | پاسخ ۲۰۰ و آدرس مستندات |
| test_products | پاسخ ۲۰۰ و وجود سه محصول |
| test_create_order | پاسخ ۲۰۱، مبلغ ۱۰۰۰۰۰ و ثبت یک سفارش |
| test_invalid_quantity | رد تعداد صفر با ۴۲۲ |
| test_insufficient_stock | رد درخواست شش کوله با موجودی پنج و کد ۴۰۰ |
| test_enough_stock | پذیرش تعداد دقیقاً برابر موجودی در تابع کمکی |

در [تست‌های API](../tests/test_api.py)، شیء TestClient درخواست‌ها را مستقیماً به برنامه می‌دهد. نیازی به اجرای جداگانه Uvicorn نیست. تابع reset_orders با autouse پیش از هر تست این فایل فهرست را خالی می‌کند. اجرای تست هنگام yield انجام می‌شود و بعد از آن پاک‌سازی تکرار می‌شود.

در اجرای محلی شش تست گذشتند و دو هشدار سازگاری کتابخانه‌ها ثبت شد. هنوز برای کالای ناشناخته آزمون خودکار مستقلی وجود ندارد. در آزمایش دستی، شناسه ۹۹ پاسخ ۴۰۴ داد.

[الگوی AAA و مثال مرزی](AAA.md) · [راهنمای pytest](https://docs.pytest.org/en/stable/getting-started.html)
