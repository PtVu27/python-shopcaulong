from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('danh-muc/', views.category_list, name='category_list'),
    path('danh-muc/<slug:slug>/', views.category_detail, name='category'),
    path('san-pham/<slug:slug>/', views.product_detail, name='product'),
    path('tim-kiem/', views.search, name='search'),
    path('gio-hang/', views.cart, name='cart'),
    path('them-gio-hang/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cap-nhat-gio-hang/<int:item_id>/', views.update_cart, name='update_cart'),
    path('xoa-gio-hang/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('thanh-toan/', views.checkout, name='checkout'),
    path('dat-hang-thanh-cong/<str:order_number>/', views.order_success, name='order_success'),
    path('dang-ky/', views.register_view, name='register'),
    path('dang-nhap/', views.login_view, name='login'),
    path('dang-xuat/', views.logout_view, name='logout'),
]
