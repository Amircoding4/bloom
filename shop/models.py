from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse



# -------------------------------
# دسته‌بندی محصولات
# -------------------------------
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="نام دسته")
    parent = models.ForeignKey(
        'self', on_delete=models.CASCADE, null=True, blank=True, related_name='children'
    )
    description = models.TextField(blank=True, verbose_name="توضیحات")
    image = models.ImageField(upload_to='categories/', null=True, blank=True, verbose_name="تصویر")

    def __str__(self):
        return self.name


# -------------------------------
# محصولات فروشگاه
# -------------------------------
class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام محصول")
    price = models.PositiveIntegerField(verbose_name="قیمت (تومان)")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    image = models.ImageField(upload_to='products/', null=True, blank=True, verbose_name="تصویر")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="دسته‌بندی")

    def __str__(self):
        return self.name


# -------------------------------
# آیتم‌های سبد خرید
# -------------------------------
# shop/models.py
from django.db import models
from django.conf import settings
from django.contrib import admin
from .models import Product, Category



from django.db import models
from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            # اطمینان از یکتا بودن
            while Category.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/')
    stock = models.PositiveIntegerField(default=0)  # مقدار پیش‌فرض 0

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            # اطمینان از یکتا بودن
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class CartItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def total_price(self):
        return self.quantity * self.product.price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

# -------------------------------
# خدمات باغبانی
# -------------------------------
from django.db import models
from django.conf import settings

STATUS_CHOICES = [
    ('pending', 'در انتظار'),
    ('approved', 'تأیید شده'),
    ('rejected', 'رد شده'),
]

class GardeningService(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class BookingRequest(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.SET_NULL, 
        null=True, blank=True
    )
    service = models.ForeignKey(GardeningService, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"{self.name} - {self.service.name}"


# -------------------------------
# بسته‌ها و قیمت‌ها
# -------------------------------
class ServicePackage(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام بسته")
    summary = models.TextField(verbose_name="توضیحات")
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="قیمت")

    def __str__(self):
        return self.name

    @property
    def price_display(self):
        if self.price is not None:
            return f"{self.price:,} تومان"
        return "تماس بگیرید"


# -------------------------------
# گالری نمونه‌کارها
# -------------------------------
class GalleryImage(models.Model):
    image = models.ImageField(upload_to='gallery/', verbose_name="تصویر")
    caption = models.CharField(max_length=200, blank=True, verbose_name="توضیح")
    is_before_after = models.BooleanField(default=False, verbose_name="قبل/بعد")

    def __str__(self):
        return self.caption or f"تصویر {self.id}"


# -------------------------------
# سؤالات متداول
# -------------------------------
class FAQ(models.Model):
    question = models.CharField(max_length=255, verbose_name="سؤال")
    answer = models.TextField(verbose_name="پاسخ")

    def __str__(self):
        return self.question


# -------------------------------
# درخواست رزرو / بازدید
# -------------------------------
from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=400)
    long_description = models.TextField(blank=True)
    icon = models.ImageField(upload_to='services/icons/', blank=True)

    def __str__(self):
        return self.title

# shop/models.py
from django.db import models
from django.conf import settings

class BookingRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'در انتظار'),
        ('accepted', 'تایید شده'),
        ('canceled', 'لغو شده'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    service = models.ForeignKey('GardeningService', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

from django.db import models
from django.contrib.auth.models import User

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'در انتظار'),
        ('processing', 'در حال پردازش'),
        ('completed', 'تکمیل شده'),
        ('cancelled', 'لغو شده'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cart_items = models.ManyToManyField('CartItem')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_price(self):
        return sum(item.quantity * item.product.price for item in self.cart_items.all())


# shop/models.py
from django.db import models

class Bundle(models.Model):
    name = models.CharField(max_length=200)
    short_description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="bundles/", blank=True, null=True)
    items = models.ManyToManyField("Product", related_name="bundles")
    rating = models.FloatField(blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name



from django.db import models
from django.contrib.auth.models import User

class Plant(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    decor_tips = models.TextField(blank=True, null=True)
    purchase_id = models.IntegerField(blank=True, null=True)
    
    def __str__(self):
        return self.name



from django.db import models

# -------------------------------
# دسته‌بندی محصولات (ShopPot)
# -------------------------------
class ShopPotCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="نام دسته")
    slug = models.SlugField(unique=True, verbose_name="نامک (slug)")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    image = models.ImageField(upload_to='shop-pot/categories/', blank=True, null=True, verbose_name="تصویر دسته")

    class Meta:
        verbose_name = "دسته‌بندی ShopPot"
        verbose_name_plural = "دسته‌بندی‌های ShopPot"

    def __str__(self):
        return self.name

# -------------------------------
# محصولات گلدان و ابزار
# -------------------------------
class ShopPotProduct(models.Model):
    category = models.ForeignKey(
        ShopPotCategory, on_delete=models.CASCADE, related_name="products", verbose_name="دسته‌بندی"
    )
    title = models.CharField(max_length=200, verbose_name="نام محصول")
    price = models.CharField(max_length=50, verbose_name="قیمت")
    image = models.ImageField(upload_to='shop-pot/products/', blank=True, null=True, verbose_name="تصویر محصول")
    description = models.TextField(blank=True, verbose_name="توضیحات محصول")

    class Meta:
        verbose_name = "محصول ShopPot"
        verbose_name_plural = "محصولات ShopPot"

    def __str__(self):
        return self.title




from django.utils.text import slugify
import os
from django.conf import settings

class CarouselProduct(models.Model):
    name = models.CharField(max_length=255, verbose_name="نام محصول")
    price = models.PositiveIntegerField(verbose_name="قیمت (تومان)")
    description = models.TextField(blank=True, verbose_name="توضیحات")
    image = models.FilePathField(
    path=os.path.join(settings.BASE_DIR, 'static', 'images'),
    match=r".*\.(jpg|jpeg|png|gif)$",
    recursive=True,
    verbose_name="تصویر"
)
    slug = models.SlugField(unique=True, blank=True, verbose_name="آدرس محصول")  # ← اضافه کردیم blank=True

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
