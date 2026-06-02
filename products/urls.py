from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('oracle/', views.oracle_search, name='oracle_search'),
    path('<int:product_id>/', views.product_detail, name='product_detail'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/<int:category_id>/', views.category_detail, name='category_detail'),
    path("cart/", views.cart, name="cart"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/clear/", views.clear_cart, name="clear_cart"),
    path("cart/update/<int:product_id>/", views.update_cart_quantity, name="update_cart"),
]


