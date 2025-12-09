from django.shortcuts import render
from django.http import HttpResponse
from .models import Product

def home_page(request):
    products = Product.objects.all()[:5]
    # In QuerySet
    print("--- 1. In QuerySet ---")
    print(products)
    
    context = {
        'products': products,
        'title': 'Trang chủ MySite',
        'description': 'Chào mừng đến với website Django của bạn!',
        'total_products': Product.objects.count()
    }
    return render(request, 'main/home.html', context)

def about_page(request):
    context = {
        'title': 'Giới thiệu',
        'description': 'Website được xây dựng bằng Django'
    }
    return render(request, 'main/about.html', context)
