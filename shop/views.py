# shop/views.py

import json

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from django.contrib.auth.forms import AuthenticationForm

from .models import (
    Plant,
    Product,
    CartItem,
    Order,
    CarouselProduct
)
from .forms import OrderForm
from django.shortcuts import render
import json
from .serializers import CategorySerializer
from django.shortcuts import render
from django.shortcuts import render
from .models import ShopPotCategory
# shop/views.py
from django.shortcuts import render, get_object_or_404

from .models import Order

# views.py
from django.shortcuts import render, get_object_or_404, redirect
from urllib.parse import quote
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import CartItem, Product
from django.db.models import Sum, F
from .models import Plant


from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import CarouselProduct, CartItem

from django.shortcuts import render, get_object_or_404
from .models import CarouselProduct
from django.shortcuts import render, get_object_or_404
from .models import Product


# shop/views.py
from django.shortcuts import render
from .models import Product

def home(request):
    # گرفتن محصولات برای کاروسل (مثلاً 5 محصول اول)
    carousel_products = Product.objects.all()[:5]

    # گرفتن همه محصولات برای گرید محصولات شاخص
    products = Product.objects.all()

    return render(request, 'index.html', {
        'carousel_products': carousel_products,
        'products': products,
    })

# shop/views.py
from django.shortcuts import render
from .models import Product

def carousel_view(request):
    # فرض: 5 محصول شاخص برای کاروسل
    carousel_products = Product.objects.all()[:5]
    return render(request, 'carousel.html', {'carousel_products': carousel_products})
# shop/views.py
def product_grid_view(request):
    products = Product.objects.all()  # همه محصولات
    return render(request, 'product_grid.html', {'products': products})


# shop/views.py
from django.shortcuts import render, get_object_or_404
from .models import Product

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})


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

 # this loads your landing page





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


from django.shortcuts import render
from .models import Product, CartItem

def guest_cart_view(request):
    session_cart = request.session.get('cart', {})
    cart_items = []
    total = 0

    for product_id, qty in session_cart.items():
        product = Product.objects.filter(id=product_id).first()
        if product:
            cart_items.append({'product': product, 'quantity': qty})
            total += product.price * qty

    return render(request, 'cart_guest.html', {'cart_items': cart_items, 'total': total})

# shop/views_guest.py
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Product

# --- Helpers مخصوص مهمان ---
def get_guest_cart(request):
    """بازگرداندن آیتم‌های سبد خرید برای مهمان"""
    session_cart = request.session.get('cart', {})  # {product_id: quantity}
    cart_items = []
    total = 0
    for product_id, qty in session_cart.items():
        product = Product.objects.filter(id=product_id).first()
        if product:
            cart_items.append({'product': product, 'quantity': qty})
            total += product.price * qty
    return cart_items, total

def save_guest_cart(request, cart_dict):
    request.session['cart'] = cart_dict
    request.session.modified = True

# --- نمایش سبد خرید مهمان ---
def guest_cart_view(request):
    cart_items, total = get_guest_cart(request)
    return render(request, 'cart_guest.html', {'cart_items': cart_items, 'total': total})

# --- افزودن محصول به سبد ---
def guest_add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    quantity = max(1, quantity)

    cart = request.session.get('cart', {})
    cart[str(product.id)] = min(cart.get(str(product.id), 0) + quantity, product.stock)
    save_guest_cart(request, cart)

    current_qty = cart[str(product.id)]
    message = f"{product.name} به سبد اضافه شد. تعداد فعلی در سبد: {current_qty}"
    return JsonResponse({"success": True, "message": message, "quantity": current_qty})

# --- افزایش تعداد محصول ---
def guest_cart_increase(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    cart[str(product.id)] = min(cart.get(str(product.id), 0) + 1, product.stock)
    save_guest_cart(request, cart)
    quantity = cart[str(product.id)]
    return JsonResponse({"success": True, "quantity": quantity})

# --- کاهش تعداد محصول ---
def guest_cart_decrease(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        if cart[str(product_id)] > 1:
            cart[str(product_id)] -= 1
        else:
            del cart[str(product_id)]
        save_guest_cart(request, cart)
    quantity = cart.get(str(product_id), 0)
    return JsonResponse({"success": True, "quantity": quantity})

# --- حذف محصول ---
def guest_cart_remove(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    save_guest_cart(request, cart)
    return JsonResponse({"success": True, "quantity": 0})

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Product, CartItem

# --- Helpers ---
def get_cart(request):
    """بازگرداندن آیتم‌های سبد خرید برای کاربر لاگین یا ناشناس"""
    if request.user.is_authenticated:
        items = CartItem.objects.filter(user=request.user).select_related('product')
    else:
        session_cart = request.session.get('cart', {})
        items = []
        for pid, qty in session_cart.items():
            product = Product.objects.filter(id=pid).first()
            if product:
                # برای session از مدل CartItem موقت استفاده می‌کنیم
                item = CartItem(product=product, quantity=qty)
                items.append(item)
    return items

def save_session_cart(request, cart_dict):
    request.session['cart'] = cart_dict
    request.session.modified = True

# --- View صفحه سبد خرید ---
def cart_view(request):
    items = get_cart(request)
    total_price = sum(item.product.price * item.quantity for item in items)
    return render(request, 'cart.html', {'cart_items': items, 'total_price': total_price})

def add_to_cart_ajax(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.POST.get('quantity', 1))
    quantity = max(1, quantity)  # حداقل 1
    if quantity > product.stock:
        return JsonResponse({"success": False, "error": "تعداد درخواستی بیشتر از موجودی است."})

    if request.user.is_authenticated:
        item, created = CartItem.objects.get_or_create(user=request.user, product=product)
        if created:
            # فقط مقدار ورودی را قرار بده
            item.quantity = min(quantity, product.stock)
        else:
            # قبلاً وجود داشت، جمع کن
            item.quantity = min(item.quantity + quantity, product.stock)
        item.save()
        current_qty = item.quantity
    else:
        cart = request.session.get('cart', {})
        current_qty = cart.get(str(product.id), 0)
        cart[str(product.id)] = min(current_qty + quantity, product.stock)
        save_session_cart(request, cart)
        current_qty = cart[str(product.id)]

    message = f"{product.name} به سبد اضافه شد. تعداد فعلی در سبد: {current_qty}"
    return JsonResponse({"success": True, "message": message, "quantity": current_qty})

# --- افزایش تعداد محصول ---
def cart_increase(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.user.is_authenticated:
        item, _ = CartItem.objects.get_or_create(user=request.user, product=product)
        item.quantity = min(item.quantity + 1, product.stock)
        item.save()
        quantity = item.quantity
    else:
        cart = request.session.get('cart', {})
        cart[str(product.id)] = min(cart.get(str(product.id), 0) + 1, product.stock)
        save_session_cart(request, cart)
        quantity = cart[str(product.id)]
    return JsonResponse({"success": True, "quantity": quantity})

# --- کاهش تعداد محصول ---
def cart_decrease(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.user.is_authenticated:
        try:
            item = CartItem.objects.get(user=request.user, product=product)
            if item.quantity > 1:
                item.quantity -= 1
                item.save()
            else:
                item.delete()
            quantity = item.quantity if item.id else 0
        except CartItem.DoesNotExist:
            quantity = 0
    else:
        cart = request.session.get('cart', {})
        if str(product.id) in cart:
            if cart[str(product.id)] > 1:
                cart[str(product.id)] -= 1
            else:
                del cart[str(product.id)]
            save_session_cart(request, cart)
        quantity = cart.get(str(product.id), 0)
    return JsonResponse({"success": True, "quantity": quantity})

# --- حذف محصول از سبد ---
def cart_remove(request, product_id):
    if request.user.is_authenticated:
        CartItem.objects.filter(user=request.user, product_id=product_id).delete()
    else:
        cart = request.session.get('cart', {})
        cart.pop(str(product_id), None)
        save_session_cart(request, cart)
    return JsonResponse({"success": True, "quantity": 0})






def category_view(request):
    with open('mock_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    serializer = CategorySerializer(data=data, many=True)
    serializer.is_valid()  # چون داده‌ها فرضی هستند، احتمالاً بدون مشکل است

    context = {
        "categories": serializer.data
    }
    return render(request, 'category.html', context)




# shop/views.py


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


from django.shortcuts import render, get_object_or_404
from .models import Product



from django.shortcuts import render, get_object_or_404
from .models import Category

def apartment_plants(request):
    category = get_object_or_404(Category, name="گیاهان آپارتمانی")
    products = category.products.all()  # همه محصولات این دسته
    return render(request, 'categories/apartment-plants.html', {'category': category, 'products': products})




# shop/views.py
from django.shortcuts import render, redirect
from .forms import OrderForm
from .models import CartItem, Order
from django.contrib.auth.decorators import login_required

@login_required
def checkout_view(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()
            
            cart_items = CartItem.objects.filter(user=request.user)
            order.cart_items.set(cart_items)
            cart_items.delete()
            
            return redirect('order_success', order_id=order.id)  # صفحه تایید سفارش
    else:
        form = OrderForm()
    return render(request, 'checkout.html', {'form': form})


from django.shortcuts import render

@login_required
def order_success_view(request):
    return render(request, 'order_success.html')



def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    # ساخت پیام
    message_lines = [
        f"سفارش جدید از {order.user.first_name} ({order.user.email})",
        f"جمع کل: {order.total_price} تومان",
        "محصولات:",
    ]
    for item in order.cart_items.all():
        message_lines.append(f"- {item.product.name} x {item.quantity}")

    message_text = "\n".join(message_lines)
    encoded_message = quote(message_text, safe='')

    phone_number = "989199197883"
    whatsapp_url = f"https://web.whatsapp.com/send?phone={phone_number}&text={encoded_message}"

    return render(request, 'order_success.html', {
        'whatsapp_url': whatsapp_url,
        'order': order,
    })



# shop/views.py
from django.shortcuts import render
from .models import Bundle, Product, Category  # بسته به مدل‌هایی که دارید

def combined_gifts(request):
    """صفحه‌ی بسته‌های ترکیبی هدیه (combined-gifts.html)."""

    # فیلترها از GET گرفته می‌شوند
    q = request.GET.get("q", "")
    occasion = request.GET.get("occasion", "")
    price_range = request.GET.get("price_range", "")

    bundles = Bundle.objects.all()

    if q:
        bundles = bundles.filter(name__icontains=q)
    if occasion:
        bundles = bundles.filter(tags__icontains=occasion)  # اگر tag دارید
    if price_range:
        try:
            low, high = price_range.split("-")
            bundles = bundles.filter(price__gte=low, price__lte=high)
        except:
            pass

    categories = Category.objects.all()[:10]
    recommended = Product.objects.order_by("?")[:4]

    # نمونه داده برای بخش build-your-own:
    build_options = {
        "base_boxes": Product.objects.filter(category__name__icontains="box")[:5],
        "primary_items": Product.objects.exclude(category__name__icontains="box")[:10],
        "add_ons": Product.objects.filter(category__name__icontains="addon")[:10],
    }

    context = {
        "bundles": bundles,
        "categories": categories,
        "recommended": recommended,
        "build_options": build_options,
    }
    return render(request, "categories/combined-gifts.html", context)

# shop/views.py
from django.shortcuts import render

def build_bundle(request):
    if request.method == 'POST':
        # پردازش فرم اینجا
        pass
    return render(request, 'shop/build.html')



# shop/views.py
from django.shortcuts import render

  # می‌توانید همین صفحه را یا یک template دیگر بگذارید

def outdoor_plants(request):
    return render(request, 'categories/outdoor-plants.html')


def care_guide(request):
    return render(request, 'care-guide.html')

def design_guide(request):
    return render(request, 'design-guide.html')







# views.py
from django.shortcuts import render
def care_guide(request):
    plants = [
        {
            "id": "sansevieria",
            "name": "سانسوریا",
            "latin": "Sansevieria trifasciata",
            "image": {"url": "/static/shop/img/plants/sansevieria.jpg"},
            "tagline": "گیاهی بسیار مقاوم؛ مناسب مبتدی‌ها و فضاهای کم‌نور.",
            "intro": "سانسوریا یا زبان مادرشوهر یک گیاه سایه‌دوست و کم‌نیاز است. برگ‌های عمودیِ سخت آن آب را در بافت نگه می‌دارند و گیاه به خشکی مقاوم است.",
            "light": "نور غیرمستقیم تا کم؛ تحمل نور مستقیم ضعیف.",
            "watering": "هر 2-4 هفته (بسته به دما و فصل). در زمستان آبیاری کمتر.",
            "soil": "خاک سبک و زهکشی‌دار؛ مخلوط خاک گلدانی + پرلیت/شن.",
            "fertilizer": "کود کامل رقیق ماهی یک‌بار در فصل رشد.",
            "temperature": "16–29°C",
            "humidity": "کم تا متوسط؛ رطوبت بالا لازم نیست.",
            "growth_rate": "کند تا متوسط",
            "seasonal": [
                "بهار/تابستان: هر 2–3 هفته آبیاری، کوددهی ماهانه.",
                "پاییز/زمستان: آبیاری کاهش یابد، فقط زمانی که خاک خشک شد."
            ],
            "issues": [
                {"name":"زرد شدن و نرم شدن برگ","fix":"آبیاری بیش از حد—خاک را چک کنید، اجازه دهید خشک شود؛ در صورت نیاز تعویض خاک و بهبود زهکشی."},
                {"name":"لکه‌های قهوه‌ای در لبه برگ","fix":"نور مستقیم یا خشکی—گیاه را از نور شدید دور کنید و رطوبت محیط را کمی افزایش دهید."}
            ],
            "propagation": [
                "تکثیر با جدا کردن پاجوش‌ها از ریشه (division).",
                "قلمه‌ برگ در خاک یا آب: برگ را برش داده و در خاک مرطوب قرار دهید (فرآیند کند)."
            ],
            "decor_tips": "در گلدان سفالی ساده با رنگ مات قرار گیرد؛ مناسب فضای مدرن و مینیمال.",
            "purchase_id": 1
        },
        {
            "id": "ficus",
            "name": "فیکوس",
            "latin": "Ficus elastica (Rubber plant)",
            "image": {"url": "/static/shop/img/plants/ficus.jpg"},
            "tagline": "گیاه دکوراتیو با برگ‌های بزرگ و براق؛ مناسب گوشه‌های روشن.",
            "intro": "فیکوس الاستیکا با برگ‌های بزرگِ براق، گزینه‌ای عالی برای ایجاد نقطه کانونی در فضای داخلی است. نیاز به نور روشن غیرمستقیم و مراقبت منظم دارد.",
            "light": "نور زیاد ولی فیلتر شده؛ از نور مستقیم شدید محافظت شود.",
            "watering": "هر 7–10 روز در فصل رشد؛ قبل از آبیاری سطح خاک نیمه‌خشک باشد.",
            "soil": "خاک گلدانی با مقدار کافی هوموس و زهکشی خوب.",
            "fertilizer": "هر 4–6 هفته در فصل رشد با کود متعادل.",
            "temperature": "18–25°C",
            "humidity": "متوسط تا بالا (اگر هوا خشک است از غبارپاشی استفاده کنید).",
            "growth_rate": "متوسط تا سریع (با شرایط مناسب)",
            "seasonal": [
               "برای جلوگیری از شوک فصل تغییر دما، در زمستان آبیاری کمتر و در بهار کوددهی شروع شود."
            ],
            "issues":[
               {"name":"ریزش برگ‌ها","fix":"تغییر ناگهانی دما یا نور—مکان را ثابت نگه دارید و از کشش هوای سرد جلوگیری کنید."},
               {"name":"حاشیه برگ‌های قهوه‌ای","fix":"کمبود رطوبت—رطوبت را افزایش دهید یا از سینی سنگریزه و آب استفاده کنید."}
            ],
            "propagation":[
               "قلمه ساقه در بهار با هورمون ریشه‌زایی یا قلمه هوایی برای قطرهای بزرگتر.",
               "بریدن و قرار دادن در آب تا ریشه بزند، سپس به گلدان منتقل شود."
            ],
            "decor_tips":"برای ایجاد دیوار سبزِ نقطه‌ای، فیکوس را در گلدان بلند و مات قرار دهید؛ برگ‌های براق نور را منعکس می‌کنند.",
            "purchase_id": 2
        },
        {
            "id":"pothos",
            "name":"پوتوس",
            "latin":"Epipremnum aureum",
            "image":{"url":"/static/shop/img/plants/pothos.jpg"},
            "tagline":"رونده، سازگار و عالی برای قفسه‌ها و آویزها.",
            "intro":"پوتوس یک گیاه رونده بسیار سازگار است که در نور کم هم رشد می‌کند و برگ‌های قلبی‌شکل زیبایی دارد. برای تازه‌کارها عالی است.",
            "light":"نور متوسط تا کم؛ از نور مستقیم داغ دور نگه دارید.",
            "watering":"هفته‌ای ۱ بار، اجازه دهید سطح خاک کمی خشک شود.",
            "soil":"خاک گلدانی سبک با پرلیت برای زهکشی.",
            "fertilizer":"در فصل رشد ماهی یک‌بار کود رقیق.",
            "temperature":"18–24°C",
            "humidity":"متوسط؛ در هوای خشک غبارپاشی مفید است.",
            "growth_rate":"سریع",
            "seasonal":["تابستان: کوددهی منظم؛ زمستان: آبیاری کاهش یابد."],
            "issues":[
              {"name":"برگ‌های زرد","fix":"آبیاری زیاد یا نور کمتر—خاک را بررسی و آبیاری را تنظیم کنید."},
              {"name":"حفره یا سوختگی روی برگ","fix":"نور مستقیم یا کود بیش از حد—گیاه را به مکان با نور ملایم منتقل کنید."}
            ],
            "propagation":["قلمه ساقه 10-15 سانتیمتر با گره‌ها در آب یا خاک—سریع ریشه می‌دهد."],
            "decor_tips":"پوتوس را در سبد آویز یا روی طبقه بالا قرار دهید تا برگ‌ها آویزان شوند.",
            "purchase_id":3
        },
        {
            "id":"zz",
            "name":"زامی‌کولازیا (ZZ)",
            "latin":"Zamioculcas zamiifolia",
            "image":{"url":"/static/shop/img/plants/zz.jpg"},
            "tagline":"فوق‌العاده کم‌نیاز؛ مناسب نور کم و فراموش‌کارها.",
            "intro":"زامی‌کولازیا توانایی ذخیره آب در ریزوم دارد و کمترین نگهداری را می‌طلبد. بسیار مناسب دفاتر و فضاهای داخلی.",
            "light":"نور کم تا متوسط؛ نور مستقیم را دوست ندارد.",
            "watering":"هر 2–3 هفته؛ در زمستان کمتر.",
            "soil":"خاک با زهکشی عالی (مخلوط خاک+پرلیت+شن).",
            "fertilizer":"هر 6–8 هفته کود رقیق در فصل رشد.",
            "temperature":"16–28°C",
            "humidity":"کم تا متوسط کافی است.",
            "growth_rate":"کند",
            "seasonal":["زمستان: آبیاری را بسیار کاهش دهید؛ به دلیل ذخیره آب پیازها حساس هستند."],
            "issues":[
               {"name":"قهوه‌ای شدن برگ","fix":"آبیاری بیش از حد؛ خاک را خشک کنید و زهکشی را بهتر کنید."}
            ],
            "propagation":["تقسیم ریزوم هنگام تعویض گلدان بهترین روش است."],
            "decor_tips":"گلدان مینیمال تیره برای تضاد با برگ‌های براق مناسب است.",
            "purchase_id":4
        },
        {
            "id":"monstera",
            "name":"مونسترا",
            "latin":"Monstera deliciosa",
            "image":{"url":"/static/shop/img/plants/monstera.jpg"},
            "tagline":"برگ‌های برش‌خورده و بزرگ؛ جلوهٔ خاص برای فضای داخلی.",
            "intro":"مونسترا با برگه‌های بزرگ و پرفضا به سرعت اتاق را لوکس و جنگلی می‌کند. نور روشن غیرمستقیم و رطوبت متوسط برایش عالی است.",
            "light":"نور روشن و فیلترشده؛ از نور مستقیم داغ پرهیز شود.",
            "watering":"هر 7–10 روز در فصل رشد؛ قبل از آبیاری سطح خاک را چک کنید.",
            "soil":"خاک غنی، نخاله‌های گیاهی و پرلیت/نسبت کمی پیت موس.",
            "fertilizer":"هر 4 هفته در فصل رشد با کود پتاس بالا.",
            "temperature":"18–27°C",
            "humidity":"بالا (۶۰٪+) ایده‌آل؛ غبارپاشی یا مرطوب‌کننده توصیه می‌شود.",
            "growth_rate":"نسبتاً سریع",
            "seasonal":["بهار: قیم و آویزها را چک کنید؛ زمستان: کوددهی را قطع یا کم کنید."],
            "issues":[
              {"name":"لبه برگ سوخته","fix":"نور مستقیم یا خشکی؛ گیاه را به نور غیرمستقیم منتقل و آبیاری منظم کنید."},
              {"name":"برگ‌های کوچک","fix":"نیاز به کود و نور بیشتر—مقدار کود را افزایش دهید."}
            ],
            "propagation":["قلمه ساقه با گره در آب یا هورمون ریشه‌زایی؛ قلمه هوایی برای شاخه‌های بزرگتر."],
            "decor_tips":"برای ظاهری دراماتیک، مونسترا را کنار مبلمان چوبی یا گلدان بزرگ قرار دهید.",
            "purchase_id":5
        },
        {
            "id":"philodendron",
            "name":"فیلودندرون (قلبی)",
            "latin":"Philodendron hederaceum",
            "image":{"url":"/static/shop/img/plants/philodendron.jpg"},
            "tagline":"برگ‌های قلبی و رونده — عالی برای آویز و قفسه‌ها.",
            "intro":"فیلودندرون گیاهی رونده و پرطرفدار است که نگهداری آسانی دارد و برای تازه‌کاران مناسب است.",
            "light":"نور متوسط تا روشن فیلترشده.",
            "watering":"هفته‌ای یکبار؛ اجازه دهید سطح خاک خشک شود.",
            "soil":"خاک گلدانی عمومی با زهکشی خوب.",
            "fertilizer":"در فصل رشد هر 4–6 هفته یک‌بار.",
            "temperature":"18–24°C",
            "humidity":"متوسط تا بالا",
            "growth_rate":"سریع",
            "seasonal":["تابستان: کوددهی و هرس برای رشد پرپشت؛ زمستان: آبیاری کمتر."],
            "issues":[
              {"name":"برگ زرد","fix":"کم‌آبی یا نور کم—شرایط را بررسی کنید."}
            ],
            "propagation":["قلمه ساقه با گره در آب سریعاً ریشه‌دار می‌شود."],
            "decor_tips":"آویزان در سبد یا بر روی قفسهٔ بلند برای اثر آبشاری.",
            "purchase_id":6
        },
        {
            "id":"dracaena",
            "name":"دراکِنا (Marginata)",
            "latin":"Dracaena marginata",
            "image":{"url":"/static/shop/img/plants/dracaena.jpg"},
            "tagline":"ساقه‌ای و باریک، مناسب گوشه‌های بلند فضای داخلی.",
            "intro":"دراکنای مارژیناتا با ساقه‌های باریک و تاج باریک خود مناسب فضاهای مدرن و کم‌جا است.",
            "light":"نور روشن فیلترشده؛ به نور کم نیز سازگار است اما رشد کند می‌شود.",
            "watering":"هر 7–14 روز؛ از آبیاری زیاد اجتناب کنید.",
            "soil":"خاک با زهکشی خوب",
            "fertilizer":"هر 6–8 هفته در فصل رشد",
            "temperature":"16–24°C",
            "humidity":"متوسط",
            "growth_rate":"متوسط",
            "seasonal":["زمستان آبیاری کمتر؛ تابستان غبارپاشی برای شادابی برگ."],
            "issues":[
              {"name":"نوک برگ قهوه‌ای","fix":"هوای خشک یا تجمع نمک—برگ‌ها را تمیز کنید و آب بدون کلر استفاده کنید."}
            ],
            "propagation":["قلمه ساقه یا قلمه‌های انتهایی با هورمون ریشه‌زایی."],
            "decor_tips":"گلدان‌های بلند و استوانه‌ای با رنگ تیره برای تاکید بر خط عمودی گیاه مناسب است.",
            "purchase_id":7
        },
        {
            "id":"spathiphyllum",
            "name":"اسپاتی‌فیلم (Lily)",
            "latin":"Spathiphyllum (Peace Lily)",
            "image":{"url":"/static/shop/img/plants/peace_lily.jpg"},
            "tagline":"گلدار، مناسب محیط‌های کم‌نور تا متوسط؛ هوا را نیز تصفیه می‌کند.",
            "intro":"اسپاتی‌فیلم به خاطر گل‌های سفیدش محبوب است؛ در شرایط مناسب گل می‌دهد و برای تصفیه هوا مفید است.",
            "light":"نور متوسط تا کم؛ نور مستقیم را دوست ندارد.",
            "watering":"خاک همیشه اندکی مرطوب ولی نه غرقاب؛ زمانی که سطح خاک خشک شد آبیاری کنید.",
            "soil":"خاک غنی و مرطوب با زهکشی مناسب",
            "fertilizer":"هر 4–6 هفته در فصل رشد",
            "temperature":"18–24°C",
            "humidity":"متوسط تا بالا",
            "growth_rate":"متوسط",
            "seasonal":["به گل‌دهی بیشتر نور کافی و تغذیه مناسب بدهید."],
            "issues":[
              {"name":"برگ‌های زرد و پژمرده","fix":"آبیاری ناصحیح (کم یا زیاد) — تعادل را برقرار کنید."},
              {"name":"گل ندادن","fix":"نور کافی و کود مخصوص گل‌دهی را فراهم کنید."}
            ],
            "propagation":["تقسیم بوته هنگام تعویض گلدان بهترین روش است."],
            "decor_tips":"برای جلوهٔ کلاسیک، در گلدان سفید یا چینی قرار دهید؛ مناسب اتاق خواب.",
            "purchase_id":8
        },
        {
            "id":"succulents",
            "name":"ساکولنت‌ها و کاکتوس‌ها",
            "latin":"Various Succulents & Cacti",
            "image":{"url":"/static/shop/img/plants/succulents.jpg"},
            "tagline":"کم‌نیاز، مناسب میز کار و پنجره آفتابی.",
            "intro":"ساکولنت‌ها گروهی متنوع از گیاهان گوشتی هستند که برای کاشت در گلدان‌های کوچک و نور زیاد عالی‌اند.",
            "light":"نور زیاد مستقیم (پنجره آفتابی).",
            "watering":"هر 2–4 هفته (بسته به دما و خاک)، خاک کاملاً خشک بین آبیاری‌ها.",
            "soil":"خاک کاملاً زهکشی‌دار (مخصوص کاکتوس و ساکولنت).",
            "fertilizer":"کود کم‌نیتروژن در فصل رشد (بهار/تابستان).",
            "temperature":"18–30°C",
            "humidity":"کم",
            "growth_rate":"کند تا متوسط",
            "seasonal":["زمستان: آبیاری بسیار کم؛ تابستان: افزایش تعداد آبیاری متناسب با گرما."],
            "issues":[
              {"name":"پوسیدگی ریشه","fix":"آبیاری بیش از حد؛ خاک را تعویض و ریشه‌های فاسد را حذف کنید."}
            ],
            "propagation":["قلمه برگ یا تقسیم بوته؛ اغلب از قطعات برگ یا پاجوش تکثیر می‌شوند."],
            "decor_tips":"گلدان‌های کوچک سفالی یا بتنی برای ظاهر مینیمال مناسب است.",
            "purchase_id":9
        },
        {
            "id":"calathea",
            "name":"کالاتئا (Prayer plant)",
            "latin":"Calathea spp.",
            "image":{"url":"/static/shop/img/plants/calathea.jpg"},
            "tagline":"برگ‌های نقش‌دار و شاداب؛ به رطوبت حساس است.",
            "intro":"کالاتئا به خاطر برگ‌های زیبایش شناخته می‌شود؛ رطوبت و نور ملایم برای سالم ماندنش ضروری است.",
            "light":"نور فیلتر شده و ملایم؛ از نور مستقیم جلوگیری کنید.",
            "watering":"خاک مرطوب ولی نه غرقاب؛ از آب بدون کلر استفاده شود.",
            "soil":"خاک سبک با هوموس زیاد و زهکشی مناسب.",
            "fertilizer":"کود رقیق هر 4 هفته در فصل رشد.",
            "temperature":"18–24°C",
            "humidity":"بالا (۶۰٪+) مورد نیاز",
            "growth_rate":"متوسط",
            "seasonal":["زمستان: گرما و رطوبت مناسب نگه داشته شود؛ تابستان: غبارپاشی روزانه مفید است."],
            "issues":[
              {"name":"لبه برگ قهوه‌ای","fix":"هوای خشک یا آب کلردار — مرطوب نگه دارید و از آب بدون کلر استفاده کنید."}
            ],
            "propagation":["تقسیم ریزتنه هنگام تعویض گلدان."],
            "decor_tips":"کالاتئا برای میزهای شیک و مناطق با نور ملایم عالی است؛ برگ‌های نقش‌دار آن نقطهٔ کانونی ایجاد می‌کنند.",
            "purchase_id":10
        }
    ]
    return render(request, 'care-guide.html', {'plants': plants})




def plant_encyclopedia(request):
    plants = Plant.objects.all()
    return render(request, 'plants/encyclopedia.html', {'plants': plants})


def care_guide(request):
    plants = Plant.objects.all()
    return render(request, "care-guide.html", {"plants": plants})


@login_required
def add_to_growing(request):
    if request.method == "POST":
        plant_id = request.POST.get("plant_id")
        if not plant_id:
            return JsonResponse({"status": "error", "message": "شناسه گیاه ارسال نشده است."})
        try:
            plant_id = int(plant_id)
            plant = Plant.objects.get(id=plant_id)
        except (ValueError, Plant.DoesNotExist):
            return JsonResponse({"status": "error", "message": "شناسه گیاه معتبر نمی‌باشد."})
        
        obj, created = GrowingPlant.objects.get_or_create(user=request.user, plant=plant)
        if created:
            return JsonResponse({"status": "success", "message": f"{plant.name} به لیست گیاهان در حال پرورش اضافه شد."})
        else:
            return JsonResponse({"status": "success", "message": f"{plant.name} قبلاً در لیست شما بود."})
    
    return JsonResponse({"status": "error", "message": "درخواست نامعتبر."})



# shop/views.py
# shop/views.py


def shop_pot_landing(request):
    categories = ShopPotCategory.objects.prefetch_related('products').all()
    return render(request, "categories/pots.html", {"categories": categories})



@login_required
def add_plant(request):
    """
    اضافه کردن گیاه جدید توسط کاربر.
    اگر گیاه در جدول Plant وجود نداشت، ساخته می‌شود.
    از تکراری بودن در GrowingPlant جلوگیری می‌شود.
    """
    if request.method == "POST":
        name = request.POST.get("name").strip()
        watering_interval = request.POST.get("watering_interval")

        if not name:
            messages.error(request, "نام گیاه نمی‌تواند خالی باشد.")
            return redirect("dashboard")

        try:
            # اگر گیاه وجود نداشت، ساخته می‌شود
            plant, created = Plant.objects.get_or_create(name=name)

            # بررسی تکراری بودن در جدول GrowingPlant
            if GrowingPlant.objects.filter(user=request.user, plant=plant).exists():
                messages.error(request, f"گیاه '{plant.name}' قبلاً اضافه شده است.")
            else:
                GrowingPlant.objects.create(
                    user=request.user,
                    plant=plant,
                    watering_interval=watering_interval
                )
                messages.success(request, f"گیاه '{plant.name}' با موفقیت اضافه شد.")
        except Exception as e:
            messages.error(request, f"خطا در ثبت گیاه: {str(e)}")

        return redirect("dashboard")

    return redirect("dashboard")


# نمایش محصولات در کاروسل
def carousel_products_view(request):
    carousel_products = CarouselProduct.objects.all()
    return render(request, 'carousel_products.html', {'carousel_products': carousel_products})


#شماره ی کنار دکمه سبد
from django.http import JsonResponse

def cart_count(request):
    if request.user.is_authenticated:
        # اگر کاربر لاگین کرده، تعداد اقلام در CartItem خودش
        cart_items = CartItem.objects.filter(user=request.user)
        count = sum(item.quantity for item in cart_items)
    else:
        # اگر کاربر لاگین نکرده، تعداد از session
        cart = request.session.get('cart', {})  # cart = {"product_id": quantity}
        count = sum(cart.values())

    return JsonResponse({'count': count})


