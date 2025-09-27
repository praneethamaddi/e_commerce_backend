# website/api/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.ProductListAPI.as_view(), name='api-products-list'),
    path('products/<int:pk>/', views.ProductDetailAPI.as_view(), name='api-products-detail'),
]
