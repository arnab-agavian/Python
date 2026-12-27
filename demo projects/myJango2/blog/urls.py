from . import views
from django.urls import path

urlpatterns = [
    path('blog-list/', views.blog_home, name='blog-list')
]