# کلفت (Koloft)

برنامه‌ای برای انتخاب «کلفت‌ترین فرد سال» با رأی کاربران — ساخته‌شده با ** Django 6.1 + Python + SQLite**.

## امکانات
- **صفحه اصلی / فید (Home Feed)** — مثل اینستاگرام، عکس شرکت‌کنندگان نمایش داده می‌شود.
  - **۳ نفر کلفت‌تر** (بیشترین رأی) ابتدا با نشان 🥇🥈🥉 نشان داده می‌شوند.
  - بقیه به صورت **تصادفی (رندوم)** 후에 نشان داده می‌شوند.
- **ثبت‌نام و ورود الزامی** (اعتبار سنجی نام کاربری، رمز عبور با هش()+admin)
- **آپلود عکس پروفایل** (فقط عکس، حداکثر ۴ مگابایت)
- **رأی‌دهی به سایران** (هر کاربر فقط یک بار به هر نفر؛ نمی‌تواند به خود رأی دهد)
- **داشبورد شخصی** (تعداد رأی گرفته شده و حالت «شما»)
- دیتابیس **SQLite** (بدون نیاز به MySQL/سرور جداگانه)
- فـرانت **RTL**، ریسپانسیو، dark-mode و انیمیشن‌شده، فونت Vazirmatn

## اجرا روی سیستم

پروژه شامل محیط مجازی (`.venv`) است که در آن Django و Pillow نصب شده‌اند.

```bash
cd "/Users/alisetayesh/Documents/Default Project/KoloftKade"

# فعال‌سازی محیط مجازی
source .venv/bin/activate

# اجرای سرور توسعهjango
python manage.py runserver
```

سپس مرورگر را باز کنید:

```
http://localhost:8000
```

- صفحه اصلی = فید عکس‌ها (قابل مشاهده برای همه)
- ثبت‌نام / ورود برای امکان آپلود عکس و رأی‌دهی الزامی است
- داشبورد شخصی بعد از ورود

## ساخت 슈رپر یوزر (برای ورود به پنل مدیریت)

```bash
source .venv/bin/activate
python manage.py createsuperuser
```

سپس به `http://localhost:8000/admin/` بروید.

## ساختار فایل‌ها
```
koloftkade/        # تنظیمات پروژه (settings, urls, wsgi)
core/              # اپلیکیشن اصلی
  models.py        # Profile (عکس پروفایل)، Vote (رأی)
  views.py         # home (فید), dashboard, register, login, logout, upload_photo, vote
  urls.py          # مسیرهای برنامه
  forms.py         # RegisterForm, ProfilePhotoForm
  admin.py         # ثبت مدل‌ها در پنل مدیریت
templates/core/    # قالب‌ها (base, home, dashboard, login, register, upload)
static/css/styles.css   # استایل RTL مدرن و شیک
media/             # پوشه ذخیره عکس‌های آپلودی
db.sqlite3         # دیتابیس SQLite
manage.py          # ابزار مدیریت Django
```

## نکات امنیتی
- رمز عبور با `make_password` ذخیره می‌شود.
- فایل آپلودی فقط در صورت معتبر بودن نوع MIME عکس و حداکثر ۴ مگابایت پذیرفته می‌شود.
- هر کاربر فقط یک بار به هر فرد دیگر می‌تواند رأی دهد و نمی‌تواند به خودتان رأی دهد.
- محافظت CSRF در همه فرم‌ها فعال است.

## نیازمند
Python 3 + Django (همه در `.venv` نصب شده است) و Pillow برای فیلد عکس.
