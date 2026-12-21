from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def about(request):
    return HttpResponse('<h1>This is the about page.</h1>')

def articles_by_year(request, year):
    return HttpResponse(f'<h1>Articles from the year: {year}</h1>')

def article_detail(request, **kwargs):
    year = kwargs.get('year')
    month = kwargs.get('month')
    slug = kwargs.get('slug')
    return HttpResponse(f'<h1>Article Detail - Year: {year}, Month: {month}, Slug: {slug}</h1>')