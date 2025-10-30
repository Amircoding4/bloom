from ..models import Order, CartItem

def create_order_from_cart(user, form):
    """ایجاد سفارش از آیتم‌های سبد خرید کاربر"""
    order = form.save(commit=False)
    order.user = user
    order.save()

    cart_items = CartItem.objects.filter(user=user)
    order.cart_items.set(cart_items)
    cart_items.delete()

    return order
