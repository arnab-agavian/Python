from django.shortcuts import render
from datetime import datetime

class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, product_id, quantity=1):
        product_id = str(product_id)
        if product_id in self.cart:
            self.cart[product_id] += quantity
        else:
            self.cart[product_id] = quantity
        self.save()

    def remove(self, product_id):
        product_id = str(product_id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

def cartItems(request):
    cart_items = [
        {'id': 1, 'name': 'Product 1', 'quantity': 2, 'price': 10.99, 'created_at': datetime.now()},
        {'id': 2, 'name': 'Product 2', 'quantity': 1, 'price': 20.99, 'created_at': datetime.now()},
        {'id': 3, 'name': 'Product 3', 'quantity': 3, 'price': 15.99, 'created_at': datetime.now()},
    ]
    return render(request, 'cart_items.html', {'cart_items': cart_items})