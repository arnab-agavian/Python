from django.http import HttpResponse

def product_list(request):
    return HttpResponse('<h1>Product List</h1>')

def product_detail(request, product_id):
    return HttpResponse(f'<h1>Product Detail for Product ID: {product_id}</h1>')

def cart(request):
    return HttpResponse('<h1>Shopping Cart</h1>')

def cartItem(request, item_id):
    return HttpResponse(f'<h1>Cart Item Detail for Item ID: {item_id}</h1>')