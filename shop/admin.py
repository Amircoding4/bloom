# shop/admin.py
from django.contrib import admin
from .models import (
    Category, Product, CartItem,
    GardeningService, BookingRequest, Order,
    Plant,
    ShopPotCategory, ShopPotProduct,
    CarouselProduct
)

# ===========================
# Category & Product
# ===========================
try:
    admin.site.unregister(Category)
except admin.sites.NotRegistered:
    pass

class ProductInline(admin.TabularInline):
    model = Product
    extra = 1
    fields = ('name', 'price', 'description', 'image')
    show_change_link = True

from django.contrib import admin
from .models import Product, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'stock', 'category', 'created_at', 'updated_at')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('name', 'price', 'stock', 'category', 'image', 'description')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(CartItem)
class CartItemAdminConfig(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity', 'total_price')
    search_fields = ('user__username', 'product__name')
    list_filter = ('user',)

# ===========================
# Gardening & Booking
# ===========================
from django.contrib import admin
from .models import BookingRequest, GardeningService

@admin.register(GardeningService)
class GardeningServiceAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'email', 'service', 'status', 'created_at')
    list_filter = ('status', 'service', 'created_at')
    search_fields = ('name', 'phone', 'email', 'service__name')
    ordering = ('-created_at',)

# ===========================
# Orders
# ===========================
try:
    admin.site.unregister(Order)
except admin.sites.NotRegistered:
    pass

@admin.register(Order)
class OrderAdminConfig(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'id')
    readonly_fields = ('id', 'created_at')

# ===========================
# Plant & GrowingPlant
# ===========================
@admin.register(Plant)
class PlantAdminConfig(admin.ModelAdmin):
    list_display = ("id", "name", "description", "purchase_id")
    search_fields = ("name", "description")
    list_filter = ("purchase_id",)
    ordering = ("id",)


# ===========================
# ShopPot
# ===========================
@admin.register(ShopPotCategory)
class ShopPotCategoryAdminConfig(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(ShopPotProduct)
class ShopPotProductAdminConfig(admin.ModelAdmin):
    list_display = ("title", "category", "price")
    list_filter = ("category",)
    search_fields = ("title", "description")

# ===========================
# Carousel Products
# ===========================
@admin.register(CarouselProduct)
class CarouselProductAdminConfig(admin.ModelAdmin):
    list_display = ("name", "price", "slug")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ("price",)
    ordering = ("-id",)
    readonly_fields = ("id",)
