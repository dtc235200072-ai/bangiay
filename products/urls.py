from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='home'),
    path('detail/<int:product_id>/', views.product_detail, name='detail'),
    path('category/<str:name>/', views.product_by_category, name='product_by_category'),
    path('search/', views.search, name='search'),

    # wishlist
    path('wishlist/add/<int:product_id>/', views.add_wishlist, name='add_wishlist'),
]