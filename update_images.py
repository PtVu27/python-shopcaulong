# Script to update images for products and categories
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pyshop.settings')
django.setup()

from shop.models import Category, Product

# Update Category Images
category_images = {
    'vot-cau-long': 'categories/category_rackets.png',
    'giay-cau-long': 'categories/category_shoes.png',
    'quan-ao': 'categories/category_apparel.png',
    'cau-long': 'categories/category_shuttlecock.png',
    'phu-kien': 'categories/category_accessories.png',
    'day-cuoc': 'categories/category_strings.png',
}

print('Updating Category Images...')
for slug, image_path in category_images.items():
    try:
        category = Category.objects.get(slug=slug)
        category.image = image_path
        category.save()
        print(f'  [OK] {category.name}')
    except Category.DoesNotExist:
        print(f'  [ERROR] Category {slug} not found')

# Update Product Images
product_images = {
    'yonex-astrox-99-pro': 'products/yonex_astrox_99.png',
    'victor-thruster-k-9900': 'products/victor_thruster_k9900.png',
    'li-ning-n7-ii': 'products/lining_n7_racket.png',
    'mizuno-fortius-10-power': 'products/yonex_astrox_99.png',  # Reuse similar image
    'kawasaki-attack-ti10': 'products/lining_n7_racket.png',  # Reuse similar image
    'yonex-power-cushion-65z3': 'products/badminton_shoes.png',
    'victor-a960': 'products/badminton_shoes.png',  # Reuse similar image
    'ao-yonex-10512': 'products/badminton_sportswear.png',
    'short-victor-r30200': 'products/badminton_sportswear.png',  # Reuse similar image
    'cau-yonex-as50': 'products/badminton_shuttlecock.png',
    'cau-victor-champion-no1': 'products/badminton_shuttlecock.png',  # Reuse similar image
    'cuon-can-yonex-ac102ex': 'products/racket_bag.png',  # Reuse similar image
    'bao-vot-yonex-2way': 'products/racket_bag.png',
    'day-cuoc-yonex-bg65': 'products/badminton_string.png',
    'day-cuoc-yonex-bg80-power': 'products/badminton_string.png',  # Reuse similar image
}

print('')
print('Updating Product Images...')
for slug, image_path in product_images.items():
    try:
        product = Product.objects.get(slug=slug)
        product.image = image_path
        product.save()
        print(f'  [OK] {product.name}')
    except Product.DoesNotExist:
        print(f'  [ERROR] Product {slug} not found')

print('')
print('='*50)
print('All images have been updated!')
print('='*50)
print('')
print('Refresh the website to see the new images.')
