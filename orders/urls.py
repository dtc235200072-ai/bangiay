from django.urls import path
from .views import checkout, success, order_history, order_detail
from . import views

urlpatterns = [
    path('checkout/', checkout, name='checkout'),
    path('success/', success, name='success'),
    path('history/', order_history, name='order_history'),
    path('detail/<int:order_id>/', order_detail, name='order_detail'),
    path('', views.orders_home, name='orders_home'),
    path('qr/<int:order_id>/', views.qr_payment, name='qr_payment'),
]
from .views import order_detail
