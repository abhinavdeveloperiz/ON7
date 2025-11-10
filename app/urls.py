
from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.HomeView, name='home'),
    path('about/', views.AboutView, name='about'),
    path('contact/', views.ContactView, name='contact'),
    path('cart/', views.CartView, name='cart'),
    path('products/', views.ProductListView, name='product_list'),
    path('product/details/', views.ProductDetailView, name='product_detail'),
    path('my-orders/', views.MyOrdersView, name='my_orders'),
    path('my-account/', views.MyAccountView, name='my_account'),

]