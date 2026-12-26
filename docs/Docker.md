# اجرای MiniOrder با Docker

ایمیج بسته‌ای از کد، مفسر و وابستگی‌هاست. کانتینر نمونه اجرایی آن است. در این پروژه سرویس miniorder با یک کانتینر اجرا می‌شود و کاتالوگ و سفارش در یک فرایند قرار دارند.

## ساخت ایمیج از روی Dockerfile

| دستور | تأثیر در این پروژه |
|---|---|
| FROM python:3.12-slim | تصویر پایه شامل پایتون را انتخاب می‌کند |
| WORKDIR /app | پوشه کاری دستورهای بعدی را تعیین می‌کند |
| COPY requirements.txt . | فهرست وابستگی‌ها را پیش از کد منتقل می‌کند |
| RUN pip install --no-cache-dir -r requirements.txt | وابستگی‌ها را هنگام ساخت نصب می‌کند |
| COPY . . | فایل‌های باقی‌مانده پروژه را وارد تصویر می‌کند |
| CMD | هنگام شروع کانتینر، Uvicorn را روی پورت ۸۰۰۰ و همه رابط‌های داخل کانتینر اجرا می‌کند |

وقتی فقط کد تغییر می‌کند، Docker می‌تواند لایه نصب وابستگی‌ها را دوباره استفاده کند. [فهرست استثناها](../.dockerignore) پوشه‌های Git، محیط مجازی، حافظه موقت آزمون و فایل .env را کنار می‌گذارد.

## تمرین عملی

با Docker Desktop فعال، از ریشه پروژه اجرا کنید.

```powershell
docker compose up --build -d
docker compose ps
docker compose logs miniorder
Invoke-RestMethod http://127.0.0.1:8000/products
docker compose down
```

در [Compose](../docker-compose.yaml) عدد سمت چپ در `8000:8000` پورت میزبان است. اگر ویندوز آن را اشغال کرده، به جای اجرای Compose از این دو دستور استفاده کنید.

```powershell
docker build -t miniorder:lab .
docker run --rm -p 127.0.0.1:8001:8000 miniorder:lab
```

سپس [مستندات](http://127.0.0.1:8001/docs) را باز کنید. انتظار می‌رود سه محصول ببینید. با Ctrl+C اجرا را متوقف کنید. سفارش‌ها در حافظه‌اند و با شروع دوباره فرایند از بین می‌روند. این بخش راهنمای اجراست و در محیط آزمایش حاضر Docker نصب نبود.

[مستندات Docker](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/) · [Dockerfile پروژه](../Dockerfile)
