from django.urls import path
from django.shortcuts import redirect
from . import views

app_name = 'library'

urlpatterns = [
    path('', views.home_redirect),
    path('book/<str:book_hash>/', views.book_detail, name='book_detail'),
    path('random/', views.random_book, name='random_book'),
]