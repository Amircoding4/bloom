from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm

# Home page
def home(request):
    return render(request, 'index.html')


# Register view
def register_view(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "رمز عبور و تایید آن مطابقت ندارند.")
        elif User.objects.filter(username=email).exists():
            messages.error(request, "این ایمیل قبلاً ثبت شده است.")
        else:
            # Use email as username
            User.objects.create_user(username=email, password=password, first_name=fullname, email=email)
            messages.success(request, "ثبت‌نام با موفقیت انجام شد. اکنون می‌توانید وارد شوید.")
            return redirect('login')

    return render(request, 'register.html')

def home(request):
    return render(request, 'index.html')  # this loads your landing page

# Login view
def login_view(request):
    form = AuthenticationForm()
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "نام کاربری یا رمز اشتباه است.")

    return render(request, 'login.html', {'form': form})


# Logout view
def logout_view(request):
    logout(request)
    return redirect('home')
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import CartItem, Product
from django.db.models import Sum, F

@login_required
def cart_view(request):
    cart_items = CartItem.objects.filter(user=request.user)

    total_price = cart_items.aggregate(
        total=Sum(F('quantity') * F('product__price'))
    )['total'] or 0

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

@login_required
def cart_increase(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    item.quantity += 1
    item.save()
    return redirect('cart')

@login_required
def cart_decrease(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart')

@login_required
def cart_remove(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, user=request.user)
    item.delete()
    return redirect('cart')
# views.py
from django.shortcuts import render
import json
from .serializers import CategorySerializer

def category_view(request):
    with open('mock_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    serializer = CategorySerializer(data=data, many=True)
    serializer.is_valid()  # چون داده‌ها فرضی هستند، احتمالاً بدون مشکل است

    context = {
        "categories": serializer.data
    }
    return render(request, 'category.html', context)
from django.shortcuts import render

# صفحه اصلی
def home(request):
    return render(request, 'index.html')

# shop/views.py
from django.shortcuts import render

# ۱۶ دسته‌بندی
def apartment_plants(request):
    return render(request, 'categories/apartment-plants.html')

def combined_gifts(request):
    return render(request, 'categories/combined-gifts.html')

def cut_flowers(request):
    return render(request, 'categories/cut-flowers.html')

def daily_offers(request):
    return render(request, 'categories/daily-offers.html')

def decorations(request):
    return render(request, 'categories/decorations.html')

def discounted_offers(request):
    return render(request, 'categories/discounted-offers.html')

def gardening_services(request):
    return render(request, 'categories/gardening-services.html')

def gardening_supplies(request):
    return render(request, 'categories/gardening-supplies.html')

def gift_flowers(request):
    return render(request, 'categories/gift-flowers.html')

def herbal_plants(request):
    return render(request, 'categories/herbal-plants.html')

def occasion_flowers(request):
    return render(request, 'categories/occasion-flowers.html')

def online_consultation(request):
    return render(request, 'categories/online-consultation.html')

def outdoor_plants(request):
    return render(request, 'categories/outdoor-plants.html')

def pots(request):
    return render(request, 'categories/pots.html')

def seasonal_offers(request):
    return render(request, 'categories/seasonal-offers.html')

def seasonal_plants(request):
    return render(request, 'categories/seasonal-plants.html')


from django.shortcuts import render

def design_guide(request):
    """
    نمایش صفحه راهنمای دیزاین محل زندگی
    """
    return render(request, 'categories/design-guide.html')

def care_guide(request):
    """
    نمایش صفحه راهنمای دیزاین محل زندگی
    """
    return render(request, 'categories/care-guide.html')

# shop/views.py
from django.shortcuts import render
from .models import Product

def index_view(request):
    categories = [
        {'title': 'گیاهان آپارتمانی', 'url_name': 'apartment_plants', 'image_url': 'https://images.pexels.com/photos/110857/pexels-photo-110857.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گیاهان فضای باز', 'url_name': 'outdoor_plants', 'image_url': 'https://images.pexels.com/photos/110862/pexels-photo-110862.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گیاهان فصلی', 'url_name': 'seasonal_plants', 'image_url': 'https://images.pexels.com/photos/110865/pexels-photo-110865.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گیاهان دارویی و معطر', 'url_name': 'herbal_plants', 'image_url': 'https://images.pexels.com/photos/110869/pexels-photo-110869.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گل‌های شاخه‌بریده', 'url_name': 'cut_flowers', 'image_url': 'https://images.pexels.com/photos/110873/pexels-photo-110873.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گل‌های هدیه‌ای', 'url_name': 'gift_flowers', 'image_url': 'https://images.pexels.com/photos/110878/pexels-photo-110878.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گل‌های مناسبتی', 'url_name': 'occasion_flowers', 'image_url': 'https://images.pexels.com/photos/110883/pexels-photo-110883.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'گلدان‌ها و ملزومات', 'url_name': 'pots', 'image_url': 'https://images.pexels.com/photos/110888/pexels-photo-110888.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'خدمات ویژه', 'url_name': 'gardening_services', 'image_url': 'https://images.pexels.com/photos/110891/pexels-photo-110891.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'ابزار و ملزومات باغبانی', 'url_name': 'gardening_supplies', 'image_url': 'https://images.pexels.com/photos/110888/pexels-photo-110888.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'هدایای ترکیبی', 'url_name': 'combined_gifts', 'image_url': 'https://images.pexels.com/photos/110879/pexels-photo-110879.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'دکوراسیون', 'url_name': 'decorations', 'image_url': 'https://images.pexels.com/photos/110880/pexels-photo-110880.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'تخفیف‌ها', 'url_name': 'discounted_offers', 'image_url': 'https://images.pexels.com/photos/110881/pexels-photo-110881.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'مشاوره آنلاین', 'url_name': 'online_consultation', 'image_url': 'https://images.pexels.com/photos/110882/pexels-photo-110882.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'پیشنهادات روزانه', 'url_name': 'daily_offers', 'image_url': 'https://images.pexels.com/photos/110883/pexels-photo-110883.jpeg?auto=compress&cs=tinysrgb&w=800'},
        {'title': 'پیشنهادات فصلی', 'url_name': 'seasonal_offers', 'image_url': 'https://images.pexels.com/photos/110894/pexels-photo-110894.jpeg?auto=compress&cs=tinysrgb&w=800'},
    ]

    products = Product.objects.all()[:8]  # محصولات شاخص
    return render(request, 'index.html', {'categories': categories, 'products': products})

from django.shortcuts import render
from .models import Product

def apartment_plants(request):
    products = Product.objects.all()[:8]  # یا فیلتر دسته‌بندی واقعی
    return render(request, 'categories/apartment-plants.html', {'products': products})
from django.shortcuts import render, get_object_or_404
from .models import Product



from django.shortcuts import render, get_object_or_404
from .models import Category

def apartment_plants(request):
    category = get_object_or_404(Category, name="گیاهان آپارتمانی")
    products = category.products.all()  # همه محصولات این دسته
    return render(request, 'categories/apartment-plants.html', {'category': category, 'products': products})


from django.shortcuts import redirect, get_object_or_404
from .models import Product, CartItem
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Product, CartItem
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem

@login_required
def add_to_cart_ajax(request, product_id):
    if request.method == "POST":
        try:
            product = Product.objects.get(id=product_id)
            cart_item, created = CartItem.objects.get_or_create(user=request.user, product=product)
            if not created:
                cart_item.quantity += 1
                cart_item.save()
            return JsonResponse({"message": f"{product.name} با موفقیت به سبد اضافه شد!"})
        except Product.DoesNotExist:
            return JsonResponse({"error": "محصول پیدا نشد"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "درخواست نامعتبر است"}, status=400)
