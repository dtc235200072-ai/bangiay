from django.urls import path
from .views import register, dashboard, my_orders, update_profile, change_password
from . import views

urlpatterns = [
    path('register/', register),
    path('dashboard/', dashboard, name='dashboard'),
    path('orders/', my_orders),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('orders/', views.my_orders, name='my_orders'),
    path('update/', update_profile),
    path('change-password/', change_password),
]