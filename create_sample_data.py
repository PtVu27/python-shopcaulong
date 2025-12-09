# Script to create sample data for PyShop
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pyshop.settings')
django.setup()

from django.contrib.auth.models import User
from shop.models import Category, Product

# Set admin password
try:
    admin = User.objects.get(username='admin')
    admin.set_password('admin123')
    admin.save()
    print('[OK] Admin password set to: admin123')
except User.DoesNotExist:
    print('[ERROR] Admin user not found')

# Create Categories
categories_data = [
    {'name': 'Vot Cau Long', 'slug': 'vot-cau-long', 'description': 'Vot cau long cao cap tu cac thuong hieu hang dau'},
    {'name': 'Giay Cau Long', 'slug': 'giay-cau-long', 'description': 'Giay cau long chuyen dung cho san dau'},
    {'name': 'Quan Ao', 'slug': 'quan-ao', 'description': 'Quan ao the thao cau long thoang mat'},
    {'name': 'Cau Long', 'slug': 'cau-long', 'description': 'Cau long thi dau va tap luyen'},
    {'name': 'Phu Kien', 'slug': 'phu-kien', 'description': 'Cuon can, bao vot, tui dung vot'},
    {'name': 'Day Cuoc', 'slug': 'day-cuoc', 'description': 'Day cuoc vot cau long chuyen nghiep'},
]

for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults=cat_data
    )
    if created:
        print(f'[OK] Created category: {cat.name}')
    else:
        print(f'[EXISTS] Category: {cat.name}')

# Create Products
products_data = [
    # Vot Cau Long
    {'category': 'vot-cau-long', 'name': 'Yonex Astrox 99 Pro', 'slug': 'yonex-astrox-99-pro', 'price': 4500000, 'sale_price': 3990000, 'brand': 'Yonex', 'weight': '83g', 'material': 'Carbon HM Graphite', 'is_featured': True, 'stock': 15, 'description': 'Vot Yonex Astrox 99 Pro la dong vot cao cap duoc thiet ke cho nhung van dong vien chuyen nghiep. Voi cong nghe Rotational Generator System giup tang luc danh cam va phan hoi nhanh. Than vot dung chat lieu HM Graphite cao cap, cho do ben tuyet voi.'},
    {'category': 'vot-cau-long', 'name': 'Victor Thruster K 9900', 'slug': 'victor-thruster-k-9900', 'price': 3800000, 'sale_price': None, 'brand': 'Victor', 'weight': '85g', 'material': 'High Modulus Graphite', 'is_featured': True, 'stock': 20, 'description': 'Victor Thruster K 9900 la vot cau long duoc nhieu van dong vien chuyen nghiep lua chon. Thiet ke nang dau giup tang luc smash manh me, phu hop voi loi choi tan cong.'},
    {'category': 'vot-cau-long', 'name': 'Li-Ning N7 II', 'slug': 'li-ning-n7-ii', 'price': 2900000, 'sale_price': 2500000, 'brand': 'Li-Ning', 'weight': '86g', 'material': 'Carbon Fiber', 'is_featured': True, 'stock': 25, 'description': 'Li-Ning N7 II duoc su dung boi huyen thoai Lin Dan. Vot co do can bang tuyet voi, phu hop ca tan cong lan phong thu.'},
    {'category': 'vot-cau-long', 'name': 'Mizuno Fortius 10 Power', 'slug': 'mizuno-fortius-10-power', 'price': 3200000, 'sale_price': None, 'brand': 'Mizuno', 'weight': '84g', 'material': 'M-Fusion Carbon', 'is_featured': False, 'stock': 12, 'description': 'Mizuno Fortius 10 Power voi cong nghe M-Fusion cho cam giac danh cau sac net, phan hoi nhanh va chinh xac.'},
    {'category': 'vot-cau-long', 'name': 'Kawasaki Attack Ti10', 'slug': 'kawasaki-attack-ti10', 'price': 1500000, 'sale_price': 1200000, 'brand': 'Kawasaki', 'weight': '88g', 'material': 'Carbon + Titanium', 'is_featured': False, 'stock': 30, 'description': 'Kawasaki Attack Ti10 la lua chon tuyet voi cho nguoi moi bat dau. Gia thanh hop ly voi chat luong vuot troi.'},
    
    # Giay Cau Long
    {'category': 'giay-cau-long', 'name': 'Yonex Power Cushion 65Z3', 'slug': 'yonex-power-cushion-65z3', 'price': 3500000, 'sale_price': 2990000, 'brand': 'Yonex', 'weight': '300g', 'material': 'Synthetic Leather', 'is_featured': True, 'stock': 18, 'description': 'Giay Yonex Power Cushion 65Z3 voi cong nghe dem POWER CUSHION+ cho su thoai mai va bao ve toi uu khi di chuyen.'},
    {'category': 'giay-cau-long', 'name': 'Victor A960', 'slug': 'victor-a960', 'price': 2800000, 'sale_price': None, 'brand': 'Victor', 'weight': '290g', 'material': 'PU Leather', 'is_featured': False, 'stock': 22, 'description': 'Victor A960 thiet ke nhe, linh hoat, phu hop cho moi trinh do choi.'},
    
    # Quan Ao
    {'category': 'quan-ao', 'name': 'Ao Yonex 10512', 'slug': 'ao-yonex-10512', 'price': 850000, 'sale_price': 750000, 'brand': 'Yonex', 'weight': '120g', 'material': 'Polyester', 'is_featured': False, 'stock': 50, 'description': 'Ao Yonex 10512 chat lieu thoang khi, tham hut mo hoi tot, thiet ke thoi trang tre trung.'},
    {'category': 'quan-ao', 'name': 'Short Victor R-30200', 'slug': 'short-victor-r30200', 'price': 550000, 'sale_price': None, 'brand': 'Victor', 'weight': '100g', 'material': 'Polyester', 'is_featured': False, 'stock': 40, 'description': 'Quan short Victor R-30200 thoai mai, de van dong tren san cau long.'},
    
    # Cau Long
    {'category': 'cau-long', 'name': 'Cau Yonex AS50', 'slug': 'cau-yonex-as50', 'price': 480000, 'sale_price': 430000, 'brand': 'Yonex', 'weight': '5g/trai', 'material': 'Long ngong', 'is_featured': True, 'stock': 100, 'description': 'Cau Yonex AS50 la dong cau thi dau cao cap, duong bay on dinh, do ben tot.'},
    {'category': 'cau-long', 'name': 'Cau Victor Champion No.1', 'slug': 'cau-victor-champion-no1', 'price': 350000, 'sale_price': None, 'brand': 'Victor', 'weight': '5g/trai', 'material': 'Long ngong', 'is_featured': False, 'stock': 80, 'description': 'Cau Victor Champion No.1 phu hop cho tap luyen va thi dau nghiep du.'},
    
    # Phu Kien
    {'category': 'phu-kien', 'name': 'Cuon Can Yonex AC102EX', 'slug': 'cuon-can-yonex-ac102ex', 'price': 120000, 'sale_price': None, 'brand': 'Yonex', 'weight': '10g', 'material': 'PU', 'is_featured': False, 'stock': 200, 'description': 'Cuon can Yonex AC102EX tham hut mo hoi tot, chong tron hieu qua.'},
    {'category': 'phu-kien', 'name': 'Bao Vot Yonex 2-Way', 'slug': 'bao-vot-yonex-2way', 'price': 850000, 'sale_price': 750000, 'brand': 'Yonex', 'weight': '500g', 'material': 'Polyester', 'is_featured': False, 'stock': 30, 'description': 'Bao vot Yonex 2-Way dung duoc 6 vot, nhieu ngan tien loi.'},
    
    # Day Cuoc
    {'category': 'day-cuoc', 'name': 'Day Cuoc Yonex BG65', 'slug': 'day-cuoc-yonex-bg65', 'price': 180000, 'sale_price': 150000, 'brand': 'Yonex', 'weight': '12g', 'material': 'Multifilament', 'is_featured': False, 'stock': 150, 'description': 'Day cuoc Yonex BG65 la loai day cuoc pho bien nhat, can bang giua luc va do ben.'},
    {'category': 'day-cuoc', 'name': 'Day Cuoc Yonex BG80 Power', 'slug': 'day-cuoc-yonex-bg80-power', 'price': 220000, 'sale_price': None, 'brand': 'Yonex', 'weight': '12g', 'material': 'Multifilament', 'is_featured': False, 'stock': 100, 'description': 'Day cuoc Yonex BG80 Power cho luc danh manh me, phu hop nguoi choi tan cong.'},
]

vot_category = Category.objects.get(slug='vot-cau-long')

for prod_data in products_data:
    cat_slug = prod_data.pop('category')
    try:
        category = Category.objects.get(slug=cat_slug)
    except Category.DoesNotExist:
        print(f'[ERROR] Category {cat_slug} not found')
        continue
    
    prod_data['category'] = category
    prod, created = Product.objects.get_or_create(
        slug=prod_data['slug'],
        defaults=prod_data
    )
    if created:
        print(f'[OK] Created product: {prod.name}')
    else:
        print(f'[EXISTS] Product: {prod.name}')

print('')
print('=' * 50)
print('Sample data created successfully!')
print('=' * 50)
print('')
print('Admin Login:')
print('  URL: http://127.0.0.1:8000/admin/')
print('  Username: admin')
print('  Password: admin123')
print('')
