# Not created by system

from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html', {'title': 'Home'})