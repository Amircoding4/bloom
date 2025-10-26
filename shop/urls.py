from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views_guest import home, about

from .views_products import product_list, product_detail


urlpatterns = [
    # صفحه اصلی
    path('', views.home, name='home'),

    # احراز هویت
 

    # محصولات و جزئیات
    path('product/<int:product_id>/', product_detail, name='product_detail'),

    # سبد خرید
    path('add-to-cart/<int:product_id>/', views.add_to_cart_ajax, name='add_to_cart_ajax'),
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("signup/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("products/", product_list, name="product_list"),
    path("products/<int:product_id>/", product_detail, name="product_detail"),
    path("cart/", views.cart_view, name="cart"),
    path('cart/count/', views.cart_count, name='cart_count'),
    path("cart/add/<int:product_id>/", views.add_to_cart_ajax, name="add_to_cart"),
    path("cart/remove/<int:product_id>/", views.cart_remove, name="remove_from_cart"),

    #سبد کاربر مهمان
   path('guest-cart/', views.guest_cart_view, name='guest_cart'),
    path('guest-cart/add/<int:product_id>/', views.guest_add_to_cart, name='guest_add_to_cart'),
    path('guest-cart/increase/<int:product_id>/', views.guest_cart_increase, name='guest_cart_increase'),
    path('guest-cart/decrease/<int:product_id>/', views.guest_cart_decrease, name='guest_cart_decrease'),
    path('guest-cart/remove/<int:product_id>/', views.guest_cart_remove, name='guest_cart_remove'),

    # دسته‌بندی‌ها
    path('category/apartment-plants/', views.apartment_plants, name='apartment_plants'),
    path('category/care-guide/', views.care_guide, name='care_guide'),
    path('category/design-guide/', views.design_guide, name='design_guide'),
    path('category/combined-gifts/', views.combined_gifts, name='combined_gifts'),
    path('category/cut-flowers/', views.cut_flowers, name='cut_flowers'),
    path('category/daily-offers/', views.daily_offers, name='daily_offers'),
    path('category/decorations/', views.decorations, name='decorations'),
    path('category/discounted-offers/', views.discounted_offers, name='discounted_offers'),
    path('category/gardening-services/', views.gardening_services, name='gardening_services'),
    path('category/gardening-supplies/', views.gardening_supplies, name='gardening_supplies'),
    path('category/gift-flowers/', views.gift_flowers, name='gift_flowers'),
    path('category/herbal-plants/', views.herbal_plants, name='herbal_plants'),
    path('category/occasion-flowers/', views.occasion_flowers, name='occasion_flowers'),
    path('category/online-consultation/', views.online_consultation, name='online_consultation'),
    path('category/outdoor-plants/', views.outdoor_plants, name='outdoor_plants'),
    path('category/pots/', views.pots, name='pots'),
    path('category/seasonal-offers/', views.seasonal_offers, name='seasonal_offers'),
    path('category/seasonal-plants/', views.seasonal_plants, name='seasonal_plants'),

    # دیگر مسیرها
    path('checkout/', views.checkout_view, name='checkout'),
    path('order-success/<int:order_id>/', views.order_success, name='order_success'),
    path('build/', views.build_bundle, name='build_bundle'),
    path('plants/', views.plant_encyclopedia, name='plant_encyclopedia'),
    path('add_to_growing/', views.add_to_growing, name='add_to_growing'),
    path('add-plant/', views.add_plant, name='add_plant'),
    path('shop-pot/', views.shop_pot_landing, name='shop_pot_landing'),
]

# استاتیک و مدیا
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) if settings.DEBUG else []
