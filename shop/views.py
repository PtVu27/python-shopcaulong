from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Category, Product, CartItem, Order, OrderItem
from .forms import RegisterForm, LoginForm, CheckoutForm


def home(request):
    """Trang chu"""
    categories = Category.objects.filter(is_active=True)[:6]
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:12]
    new_products = Product.objects.filter(is_active=True).order_by('-created_at')[:12]
    sale_products = Product.objects.filter(is_active=True, sale_price__isnull=False)[:8]
    
    context = {
        'categories': categories,
        'featured_products': featured_products,
        'new_products': new_products,
        'sale_products': sale_products,
    }
    return render(request, 'home.html', context)


def category_list(request):
    """Trang danh muc"""
    categories = Category.objects.filter(is_active=True)
    return render(request, 'category_list.html', {'categories': categories})


def category_detail(request, slug):
    """Chi tiet danh muc"""
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True)
    
    # Filters
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    brand = request.GET.get('brand')
    sort = request.GET.get('sort', '-created_at')
    
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if brand:
        products = products.filter(brand=brand)
    
    # Sorting
    if sort in ['price', '-price', 'name', '-name', '-created_at']:
        products = products.order_by(sort)
    
    # Pagination
    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    products = paginator.get_page(page)
    
    # Get brands for filter
    brands = Product.objects.filter(category=category, is_active=True).values_list('brand', flat=True).distinct()
    
    context = {
        'category': category,
        'products': products,
        'brands': brands,
    }
    return render(request, 'category.html', context)


def product_detail(request, slug):
    """Chi tiet san pham"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category, 
        is_active=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'product.html', context)


def search(request):
    """Tim kiem san pham"""
    query = request.GET.get('q', '')
    products = Product.objects.filter(is_active=True)
    
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(brand__icontains=query)
        )
    
    # Filters
    category = request.GET.get('category')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if category:
        products = products.filter(category__slug=category)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Pagination
    paginator = Paginator(products, 12)
    page = request.GET.get('page')
    products = paginator.get_page(page)
    
    categories = Category.objects.filter(is_active=True)
    
    context = {
        'products': products,
        'query': query,
        'categories': categories,
    }
    return render(request, 'search.html', context)


def cart(request):
    """Gio hang"""
    if request.user.is_authenticated:
        cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    else:
        if not request.session.session_key:
            request.session.create()
        cart_items = CartItem.objects.filter(session_key=request.session.session_key).select_related('product')
    
    subtotal = sum(item.total_price for item in cart_items)
    shipping = 30000 if cart_items else 0
    total = subtotal + shipping
    
    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    }
    return render(request, 'cart.html', context)


def add_to_cart(request, product_id):
    """Them san pham vao gio hang"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    quantity = int(request.POST.get('quantity', 1))
    
    if request.user.is_authenticated:
        cart_item, created = CartItem.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity}
        )
    else:
        if not request.session.session_key:
            request.session.create()
        cart_item, created = CartItem.objects.get_or_create(
            session_key=request.session.session_key,
            product=product,
            defaults={'quantity': quantity}
        )
    
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        # Count total items
        if request.user.is_authenticated:
            cart_count = sum(item.quantity for item in CartItem.objects.filter(user=request.user))
        else:
            cart_count = sum(item.quantity for item in CartItem.objects.filter(session_key=request.session.session_key))
        return JsonResponse({'success': True, 'cart_count': cart_count})
    
    messages.success(request, f'Da them {product.name} vao gio hang!')
    return redirect('cart')


def update_cart(request, item_id):
    """Cap nhat so luong"""
    cart_item = get_object_or_404(CartItem, id=item_id)
    
    # Check ownership
    if request.user.is_authenticated:
        if cart_item.user != request.user:
            return JsonResponse({'success': False}, status=403)
    else:
        if cart_item.session_key != request.session.session_key:
            return JsonResponse({'success': False}, status=403)
    
    quantity = int(request.POST.get('quantity', 1))
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()
    
    return redirect('cart')


def remove_from_cart(request, item_id):
    """Xoa san pham khoi gio hang"""
    cart_item = get_object_or_404(CartItem, id=item_id)
    
    # Check ownership
    if request.user.is_authenticated:
        if cart_item.user != request.user:
            return redirect('cart')
    else:
        if cart_item.session_key != request.session.session_key:
            return redirect('cart')
    
    cart_item.delete()
    messages.success(request, 'Da xoa san pham khoi gio hang!')
    return redirect('cart')


def checkout(request):
    """Thanh toan"""
    if request.user.is_authenticated:
        cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    else:
        if not request.session.session_key:
            return redirect('cart')
        cart_items = CartItem.objects.filter(session_key=request.session.session_key).select_related('product')
    
    if not cart_items:
        messages.warning(request, 'Gio hang trong!')
        return redirect('cart')
    
    subtotal = sum(item.total_price for item in cart_items)
    shipping = 30000
    total = subtotal + shipping
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.subtotal = subtotal
            order.shipping_fee = shipping
            order.total = total
            order.save()
            
            # Create order items
            for cart_item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    product_name=cart_item.product.name,
                    price=cart_item.product.current_price,
                    quantity=cart_item.quantity
                )
                # Reduce stock
                cart_item.product.stock -= cart_item.quantity
                cart_item.product.save()
            
            # Clear cart
            cart_items.delete()
            
            messages.success(request, f'Dat hang thanh cong! Ma don hang: {order.order_number}')
            return redirect('order_success', order_number=order.order_number)
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {
                'full_name': f"{request.user.first_name} {request.user.last_name}",
                'email': request.user.email,
            }
        form = CheckoutForm(initial=initial)
    
    context = {
        'form': form,
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
    }
    return render(request, 'checkout.html', context)


def order_success(request, order_number):
    """Dat hang thanh cong"""
    order = get_object_or_404(Order, order_number=order_number)
    return render(request, 'order_success.html', {'order': order})


def register_view(request):
    """Dang ky"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            
            # Transfer cart items
            session_key = request.session.session_key
            if session_key:
                CartItem.objects.filter(session_key=session_key).update(user=user, session_key=None)
            
            messages.success(request, 'Dang ky thanh cong!')
            return redirect('home')
    else:
        form = RegisterForm()
    
    return render(request, 'register.html', {'form': form})


def login_view(request):
    """Dang nhap"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            session_key = request.session.session_key
            login(request, user)
            
            # Transfer cart items
            if session_key:
                CartItem.objects.filter(session_key=session_key).update(user=user, session_key=None)
            
            messages.success(request, 'Dang nhap thanh cong!')
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
    else:
        form = LoginForm()
    
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    """Dang xuat"""
    logout(request)
    messages.success(request, 'Dang xuat thanh cong!')
    return redirect('home')
