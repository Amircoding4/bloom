from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/',views.add_to_cart_ajax, name='add_to_cart_ajax'),
    
    path('cart/increase/<int:item_id>/', views.cart_increase, name='cart_increase'),
    path('cart/decrease/<int:item_id>/', views.cart_decrease, name='cart_decrease'),
    path('cart/remove/<int:item_id>/', views.cart_remove, name='cart_remove'),
    path('register/', views.register_view, name='register'),
    path('category/apartment-plants/', views.apartment_plants, name='apartment_plants'),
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
    path('design-guide/', views.design_guide, name='design_guide'),
    path('care-guide/', views.care_guide, name='care_guide'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
