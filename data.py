# در shell Django
import requests
from io import BytesIO
from django.core.files import File
from shop.models import Product, Category  # نام اپلیکیشن خودت را جایگزین shop کن
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "golforooshi.settings")  # نام پروژه خودت را جایگزین کن
django.setup()

from shop.models import Product, Category  # حالا می‌توانید مدل‌ها را ایمپورت کنید

# و بقیه کد اضافه کردن محصولات...

# ابتدا یک دسته‌بندی پیش‌فرض بسازیم یا از دسته‌بندی موجود استفاده کنیم
cat, created = Category.objects.get_or_create(name="گیاهان و گل‌ها")

# لیست محصولات آماده
products = [
    {"name": "گل رز هلندی", "price": 150000, "description": "گل محبوب و معطر برای هدیه", "image_url": "https://www.example.com/rose.jpg"},
    {"name": "ساکولنت آلوئه‌ورا", "price": 120000, "description": "گیاه مقاوم و تزئینی", "image_url": "https://www.example.com/aloe.jpg"},
    {"name": "بگونیا رنگارنگ", "price": 90000, "description": "گل آپارتمانی زیبا", "image_url": "https://www.example.com/begonia.jpg"},
    {"name": "کاکتوس گوشتی", "price": 80000, "description": "گیاه کم‌نیاز و مقاوم", "image_url": "https://www.example.com/cactus.jpg"},
    {"name": "فیکوس بنجامین", "price": 200000, "description": "درختچه‌ی آپارتمانی زیبا", "image_url": "https://www.example.com/ficus.jpg"},
    {"name": "نخل کنتیا", "price": 350000, "description": "گیاه بزرگ برای محیط داخلی", "image_url": "https://www.example.com/kentia.jpg"},
    {"name": "گل آزالیا", "price": 140000, "description": "گل فصلی رنگارنگ و معطر", "image_url": "https://www.example.com/azalea.jpg"},
    {"name": "زاموفیلیا", "price": 95000, "description": "گیاه مقاوم و بدون دردسر", "image_url": "https://www.example.com/zam.jpg"},
    {"name": "گل لیلیوم", "price": 180000, "description": "گل شاخه‌ای بزرگ و معطر", "image_url": "https://www.example.com/lilium.jpg"},
    {"name": "اورکیده سفید", "price": 220000, "description": "گل آپارتمانی لوکس", "image_url": "https://www.example.com/orchid.jpg"},
    {"name": "گل داوودی", "price": 130000, "description": "گل فصلی زیبا و خوشبو", "image_url": "https://www.example.com/chrysanthemum.jpg"},
    {"name": "بامبو خوش‌شانس", "price": 95000, "description": "گیاه تزئینی با نگهداری آسان", "image_url": "https://www.example.com/bamboo.jpg"},
    {"name": "نرگس زرد", "price": 110000, "description": "گل فصلی زیبا و معطر", "image_url": "https://www.example.com/daffodil.jpg"},
    {"name": "پوتوس طلایی", "price": 125000, "description": "گیاه رونده و مقاوم", "image_url": "https://www.example.com/pothos.jpg"},
    {"name": "گل شمعدانی", "price": 90000, "description": "گل آپارتمانی پرطرفدار", "image_url": "https://www.example.com/geranium.jpg"},
    {"name": "گل آهار", "price": 80000, "description": "گل کوچک و زیبا", "image_url": "https://www.example.com/ahar.jpg"},
    {"name": "کروتون رنگین", "price": 200000, "description": "برگ‌های رنگارنگ و زیبا", "image_url": "https://www.example.com/croton.jpg"},
    {"name": "برگ انجیری", "price": 350000, "description": "گیاه بزرگ و زیبا برای محیط داخلی", "image_url": "https://www.example.com/monstera.jpg"},
    {"name": "گل ختمی", "price": 140000, "description": "گل شاخه‌ای با رنگ‌های متنوع", "image_url": "https://www.example.com/hibiscus.jpg"},
    {"name": "سنسیویریا", "price": 95000, "description": "گیاه مقاوم و بدون دردسر", "image_url": "https://www.example.com/sansevieria.jpg"},
]

# اضافه کردن محصولات
for p in products:
    try:
        response = requests.get(p["image_url"])
        image_file = BytesIO(response.content)
        django_file = File(image_file, name=f"{p['name']}.jpg")
        Product.objects.create(
            name=p["name"],
            price=p["price"],
            description=p["description"],
            category=cat,
            image=django_file,
            stock=10
        )
        print(f"محصول '{p['name']}' اضافه شد.")
    except Exception as e:
        print(f"خطا در '{p['name']}': {e}")
