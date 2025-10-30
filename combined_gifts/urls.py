from django.urls import path
from . import views
from shop.views import add_to_cart_ajax, cart_view

urlpatterns = [
    path('', views.combined_gifts_view, name='combined_gifts'),
    path('load-products/', views.load_category_products, name='load_category_products'),
    path('cart/', cart_view, name='cart'),
    path('add-to-cart-ajax/<int:product_id>/', add_to_cart_ajax, name='add_to_cart_ajax'),
    
]
