from django.urls import path
from . import views
# import Cart from .views

urlpatterns = [
    path('cart-items/', views.cartItems, name='cart-items'),
]
