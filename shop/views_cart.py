from django.shortcuts import redirect, get_object_or_404, render
from .models import Product

# سشن و کارت یکپارچه
def get_cart(request):
    return request.session.setdefault("cart", {})

def add_to_cart(request, product_id):
    cart = get_cart(request)
    cart[product_id] = cart.get(product_id, 0) + 1
    request.session.modified = True
    return redirect("cart_detail")

def remove_from_cart(request, product_id):
    cart = get_cart(request)
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session.modified = True
    return redirect("cart_detail")

def cart_detail(request):
    cart = get_cart(request)
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = []
    for product in products:
        cart_items.append({
            "product": product,
            "quantity": cart[str(product.id)]
        })
    return render(request, "shop/cart.html", {"cart_items": cart_items})
