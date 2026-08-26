from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def home(request):
    """Главная страница с списком товаров"""
    products = Product.objects.all()
    return render(request, 'catalog/home.html', {'products': products})


def product_detail(request, pk):
    """Страница с подробной информацией о товаре"""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'catalog/product_detail.html', {'product': product})