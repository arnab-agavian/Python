from django.urls import path,re_path
from . import views

urlpatterns = [
    path('about/', views.about, name='about'),
    re_path(r'^articles/(?P<year>[0-9]{4})/$', views.articles_by_year, name='articles_by_year'),
    path('articles/<int:year>/<int:month>/<slug:slug>/', views.article_detail, name='article_detail'),
]