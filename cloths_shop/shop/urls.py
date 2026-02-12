from django.contrib import admin
from django.urls import path
from shop import views

urlpatterns = [
    path('',views.index, name="home"),
    path('about/',views.about, name="about"),
    path('Product_List/',views.Product_List, name="Product_List"),
    path('Product_detail/', views.Product_detail, name="product_detail"),
    path('cart/', views.cart, name="cart"),
    path('checkout/', views.checkout, name="checkout"),
]


