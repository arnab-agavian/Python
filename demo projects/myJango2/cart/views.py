from datetime import datetime
from django.shortcuts import render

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
    # cart = Cart(request)
    # items = []
    # for product_id, quantity in cart.cart.items():
    #     items.append({'product_id': product_id, 'quantity': quantity})
    # return items
    cartItemsObj = {
        {id: 1, 'name': 'Product 1', 'quantity': 2},
        {id: 2, 'name': 'Product 2', 'quantity': 1},
        {id: 3, 'name': 'Product 3', 'quantity': 3}
    }
    return render(request, 'cart_items.html', {'cartItems': cartItemsObj}, {'title': 'Cart Items'})