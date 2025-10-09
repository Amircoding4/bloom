from django.contrib import admin
from .models import Category, Product, CartItem

# اگر Category قبلاً ثبت شده، حذفش کن
try:
    admin.site.unregister(Category)
except admin.sites.NotRegistered:
    pass

# نمایش محصولات داخل Category به صورت inline
class ProductInline(admin.TabularInline):  # یا StackedInline
    model = Product
    extra = 1
    fields = ('name', 'price', 'description', 'image')
    show_change_link = True

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent')
    search_fields = ('name',)
    list_filter = ('parent',)
    ordering = ('name',)
    inlines = [ProductInline]  # محصولات داخل دسته‌بندی نمایش داده میشه

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    ordering = ('name',)

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity')
    search_fields = ('user__username', 'product__name')
