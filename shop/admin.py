from django.contrib import admin
from .models import Category, Product, CartItem, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'sale_price', 'stock', 'is_featured', 'is_active', 'created_at']
    list_filter = ['category', 'is_featured', 'is_active', 'brand', 'created_at']
    search_fields = ['name', 'description', 'brand']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['price', 'sale_price', 'stock', 'is_featured', 'is_active']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Thong tin co ban', {
            'fields': ('category', 'name', 'slug', 'description')
        }),
        ('Gia va kho', {
            'fields': ('price', 'sale_price', 'stock')
        }),
        ('Hinh anh', {
            'fields': ('image', 'image_2', 'image_3')
        }),
        ('Thong so', {
            'fields': ('brand', 'weight', 'material'),
            'classes': ('collapse',)
        }),
        ('Tuy chon', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Thoi gian', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'quantity', 'created_at']
    list_filter = ['created_at']
    search_fields = ['product__name', 'user__username']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'product_name', 'price', 'quantity']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'full_name', 'phone', 'total', 'status', 'payment_method', 'created_at']
    list_filter = ['status', 'payment_method', 'created_at', 'city']
    search_fields = ['order_number', 'full_name', 'phone', 'email']
    readonly_fields = ['order_number', 'subtotal', 'total', 'created_at', 'updated_at']
    list_editable = ['status']
    inlines = [OrderItemInline]
    fieldsets = (
        ('Thong tin don hang', {
            'fields': ('order_number', 'status', 'payment_method')
        }),
        ('Thong tin khach hang', {
            'fields': ('user', 'full_name', 'email', 'phone')
        }),
        ('Dia chi giao hang', {
            'fields': ('address', 'city', 'note')
        }),
        ('Thanh toan', {
            'fields': ('subtotal', 'shipping_fee', 'total')
        }),
        ('Thoi gian', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product_name', 'price', 'quantity']
    list_filter = ['order__created_at']
    search_fields = ['product_name', 'order__order_number']
