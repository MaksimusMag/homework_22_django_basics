from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Пустой путь для работы сайта
    path('contacts/', views.contacts, name='contacts'),
]