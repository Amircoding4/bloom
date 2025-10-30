from django.shortcuts import render
from .models import CombinedGift, GiftBox, Chocolate, Toy

def combined_gifts_view(request):
    combined_gifts = CombinedGift.objects.all()
    context = {
        'combined_gifts': combined_gifts
    }
    return render(request, 'combined_gifts.html', context)
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from shop.models import Product  # اگر مدل محصول در اپ shop است
from django.db.models import Q

@csrf_exempt
def load_category_products(request):
    """
    دریافت محصولات یک دسته با AJAX
    """
    category = request.GET.get('category')

    # هم نام و هم اسلاگ را بررسی کن
    products = Product.objects.filter(category__slug=category)[:12]


    data = [
        {
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "image": p.image.url if getattr(p, "image", None) else "",
        }
        for p in products
    ]

    return JsonResponse({"success": True, "products": data})
