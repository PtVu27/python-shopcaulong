from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="Ten danh muc")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Hinh anh")
    description = models.TextField(blank=True, verbose_name="Mo ta")
    is_active = models.BooleanField(default=True, verbose_name="Hien thi")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Danh muc"
        verbose_name_plural = "Danh muc"
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('category', kwargs={'slug': self.slug})


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Danh muc")
    name = models.CharField(max_length=200, verbose_name="Ten san pham")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(verbose_name="Mo ta")
    price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="Gia goc")
    sale_price = models.DecimalField(max_digits=12, decimal_places=0, blank=True, null=True, verbose_name="Gia khuyen mai")
    image = models.ImageField(upload_to='products/', verbose_name="Hinh anh")
    image_2 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Hinh anh 2")
    image_3 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Hinh anh 3")
    stock = models.PositiveIntegerField(default=0, verbose_name="Ton kho")
    brand = models.CharField(max_length=100, blank=True, verbose_name="Thuong hieu")
    weight = models.CharField(max_length=50, blank=True, verbose_name="Trong luong")
    material = models.CharField(max_length=100, blank=True, verbose_name="Chat lieu")
    is_featured = models.BooleanField(default=False, verbose_name="Noi bat")
    is_active = models.BooleanField(default=True, verbose_name="Hien thi")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "San pham"
        verbose_name_plural = "San pham"
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('product', kwargs={'slug': self.slug})

    @property
    def current_price(self):
        if self.sale_price:
            return self.sale_price
        return self.price

    @property
    def discount_percent(self):
        if self.sale_price and self.price > 0:
            return int(((self.price - self.sale_price) / self.price) * 100)
        return 0

    @property
    def is_in_stock(self):
        return self.stock > 0


class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart_items', null=True, blank=True)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Gio hang"
        verbose_name_plural = "Gio hang"

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    @property
    def total_price(self):
        return self.product.current_price * self.quantity


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Cho xu ly'),
        ('confirmed', 'Da xac nhan'),
        ('shipping', 'Dang giao hang'),
        ('delivered', 'Da giao hang'),
        ('cancelled', 'Da huy'),
    ]

    PAYMENT_CHOICES = [
        ('cod', 'Thanh toan khi nhan hang'),
        ('bank', 'Chuyen khoan ngan hang'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    full_name = models.CharField(max_length=100, verbose_name="Ho ten")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=15, verbose_name="So dien thoai")
    address = models.TextField(verbose_name="Dia chi")
    city = models.CharField(max_length=100, verbose_name="Thanh pho")
    note = models.TextField(blank=True, verbose_name="Ghi chu")
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='cod', verbose_name="Phuong thuc thanh toan")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Trang thai")
    subtotal = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    shipping_fee = models.DecimalField(max_digits=12, decimal_places=0, default=30000)
    total = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Don hang"
        verbose_name_plural = "Don hang"
        ordering = ['-created_at']

    def __str__(self):
        return f"Don hang #{self.order_number}"

    def save(self, *args, **kwargs):
        if not self.order_number:
            import datetime
            import random
            now = datetime.datetime.now()
            self.order_number = f"PY{now.strftime('%Y%m%d')}{random.randint(1000, 9999)}"
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    product_name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=12, decimal_places=0)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = "Chi tiet don hang"
        verbose_name_plural = "Chi tiet don hang"

    def __str__(self):
        return f"{self.product_name} x {self.quantity}"

    @property
    def total_price(self):
        return self.price * self.quantity
