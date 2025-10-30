from django.db.models import Sum, F
from django.shortcuts import get_object_or_404
from ..models import CartItem, Product

def get_user_cart(user):
    """برگرداندن آیتم‌های سبد خرید کاربر"""
    return CartItem.objects.filter(user=user)

def get_cart_total_price(user):
    """محاسبه جمع کل قیمت سبد خرید"""
    cart_items = get_user_cart(user)
    return cart_items.aggregate(total=Sum(F('quantity') * F('product__price')))['total'] or 0

def add_to_cart(user, product_id, quantity=1):
    """افزودن محصول به سبد خرید"""
    product = get_object_or_404(Product, id=product_id)
    item, created = CartItem.objects.get_or_create(user=user, product=product)
    if not created:
        item.quantity += quantity
    item.save()
    return item

def remove_from_cart(user, item_id):
    """حذف آیتم از سبد خرید"""
    item = get_object_or_404(CartItem, id=item_id, user=user)
    item.delete()

def increase_item_quantity(user, item_id):
    """افزایش تعداد آیتم در سبد"""
    item = get_object_or_404(CartItem, id=item_id, user=user)
    item.quantity += 1
    item.save()
    return item

def decrease_item_quantity(user, item_id):
    """کاهش تعداد آیتم در سبد"""
    item = get_object_or_404(CartItem, id=item_id, user=user)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
