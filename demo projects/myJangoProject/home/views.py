from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
# def home(request):
#     return render(request, 'home/home.html', {'title': 'Home'})

def home(request):
    return HttpResponse('<h1>Hello, World!</h1>')