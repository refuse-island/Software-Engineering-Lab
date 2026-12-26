# راهنمای خط‌به‌خط GitHub Actions

شماره‌ها مطابق [فایل اصلی](../.github/workflows/ci.yml) هستند. تورفتگی‌ها گروه‌بندی YAML را مشخص می‌کنند.

| خط | دستور | کارکرد |
|---|---|---|
| 1 | `name: MiniOrder CI and Package` | نام اجرا در صفحه Actions |
| 3 | `on:` | رویدادهای آغاز اجرا |
| 4 | `push:` | ارسال تغییرات به مخزن |
| 5 | `branches: [main]` | فقط ارسال به شاخه main |
| 6 | `pull_request:` | درخواست ادغام |
| 7 | `branches: [main]` | شاخه مقصد درخواست باید main باشد |
| 9 | `permissions:` | محدودیت مجوز توکن گردش‌کار |
| 10 | `contents: read` | اجازه خواندن محتوای مخزن |
| 12 | `jobs:` | تعریف کارها |
| 13 | `test-and-package:` | شناسه کار مشترک تست و بسته‌بندی |
| 14 | `runs-on: ubuntu-latest` | ماشین مجازی اوبونتو برای اجرای مراحل |
| 16 | `steps:` | ترتیب مراحل کار |
| 17 | `- name: Download source code` | عنوان مرحله دریافت کد |
| 18 | `uses: actions/checkout@v6` | دریافت نسخه مربوط به رویداد با checkout نسخه ۶ |
| 20 | `- name: Setup Python` | عنوان مرحله تنظیم پایتون |
| 21 | `uses: actions/setup-python@v5` | فراخوانی setup-python نسخه ۵ |
| 22 | `with:` | شروع ورودی‌های این اکشن |
| 23 | `python-version: '3.12'` | انتخاب پایتون ۳٫۱۲ |
| 25 | `- name: Install dependencies` | عنوان نصب وابستگی‌ها |
| 26 | `run: \|` | اجرای چند خط فرمان در یک مرحله |
| 27 | `python -m pip install -r requirements.txt` | نصب بسته‌های requirements.txt با همان مفسر |
| 28 | `python -m pip install pytest` | نصب pytest که در فهرست وابستگی‌ها هم آمده و معمولاً تکراری است |
| 30 | `- name: Check Python syntax` | عنوان بررسی نحو |
| 31 | `run: python -m compileall -q app` | کامپایل فایل‌های پایتون در app با خروجی کم، بدون اجرای تست رفتاری |
| 33 | `- name: Run tests` | عنوان مرحله تست |
| 34 | `run: python -m pytest -q` | اجرای تست‌ها با خروجی خلاصه و توقف مراحل عادی بعدی در صورت شکست |
| 36 | `- name: Package application` | عنوان بسته‌بندی |
| 37 | `run: \|` | شروع دستورهای پوسته |
| 38 | `mkdir -p dist` | ساخت پوشه خروجی در صورت نبودن آن |
| 39 | `zip -r dist/miniorder-source.zip app requirements.txt README.md` | فشرده‌سازی app و فایل وابستگی‌ها و راهنمای اصلی؛ مستندات و تست‌ها در فهرست ورودی نیستند |
| 41 | `- name: Upload artifact` | عنوان ذخیره خروجی |
| 42 | `uses: actions/upload-artifact@v4` | اجرای upload-artifact نسخه ۴ |
| 43 | `with:` | شروع گزینه‌های بارگذاری |
| 44 | `name: miniorder-package` | نام بسته در صفحه اجرای گردش‌کار |
| 45 | `path: dist/miniorder-source.zip` | مسیر ZIP ساخته‌شده |
| 46 | `if-no-files-found: error` | نبود فایل باید باعث خطا شود |
| 47 | `retention-days: 7` | مدت نگهداری درخواستی هفت روز |

## نکته عملی

این بسته برای دریافت کد برنامه است. Dockerfile و پوشه docs در ZIP این گردش‌کار قرار نمی‌گیرند. مسیر app ممکن است فایل‌های موقت کامپایل را هم داشته باشد. نتیجه واقعی هر اجرا را در [Actions مخزن](https://github.com/refuse-island/Software-Engineering-Lab/actions) ببینید. ساخت ZIP به معنی استقرار سرویس نیست.

[راهنمای رسمی گردش‌کارها](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows)
