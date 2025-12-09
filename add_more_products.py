# Script to add more products to PyShop
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pyshop.settings')
django.setup()

from shop.models import Category, Product

# New Products Data
new_products = [
    # Vot Cau Long - them 5 san pham moi
    {
        'category': 'vot-cau-long',
        'name': 'Yonex Nanoflare 800',
        'slug': 'yonex-nanoflare-800',
        'price': 4200000,
        'sale_price': 3800000,
        'brand': 'Yonex',
        'weight': '78g',
        'material': 'Toray M40X Carbon',
        'is_featured': True,
        'stock': 18,
        'image': 'products/yonex_nanoflare.png',
        'description': 'Yonex Nanoflare 800 la vot cau long sieu nhe voi trong luong chi 78g. Cong nghe Sonic Flare System giup tang toc do swing va phan ung nhanh. Thich hop cho nguoi choi tan cong nhanh.'
    },
    {
        'category': 'vot-cau-long',
        'name': 'Victor Auraspeed 90K',
        'slug': 'victor-auraspeed-90k',
        'price': 3600000,
        'sale_price': None,
        'brand': 'Victor',
        'weight': '82g',
        'material': 'High Resilience Modulus Graphite',
        'is_featured': True,
        'stock': 14,
        'image': 'products/victor_auraspeed.png',
        'description': 'Victor Auraspeed 90K duoc thiet ke cho toc do. Cong nghe AERO-SWORD giup giam luc can khong khi, tang toc do danh cau. Lua chon hoan hao cho nguoi choi thich toc do.'
    },
    {
        'category': 'vot-cau-long',
        'name': 'Li-Ning Windstorm 79H',
        'slug': 'li-ning-windstorm-79h',
        'price': 2600000,
        'sale_price': 2200000,
        'brand': 'Li-Ning',
        'weight': '79g',
        'material': 'Wing Stabilizer Carbon',
        'is_featured': False,
        'stock': 20,
        'image': 'products/lining_windstorm.png',
        'description': 'Li-Ning Windstorm 79H sieu nhe, linh hoat. Thiet ke dau vot mong giup tang toc do swing. Phu hop cho nguoi choi nghiep du va ban chuyen.'
    },
    {
        'category': 'vot-cau-long',
        'name': 'Yonex Duora Z-Strike',
        'slug': 'yonex-duora-z-strike',
        'price': 4800000,
        'sale_price': 4300000,
        'brand': 'Yonex',
        'weight': '88g',
        'material': 'Nanometric DR + Tungsten',
        'is_featured': True,
        'stock': 10,
        'image': 'products/yonex_astrox_99.png',
        'description': 'Yonex Duora Z-Strike la vot 2 mat, ket hop suc manh va toc do. Mat forehand cho luc smash manh, mat backhand cho toc do kiem soat. Vot cao cap nhat.'
    },
    {
        'category': 'vot-cau-long',
        'name': 'Victor Jetspeed S12',
        'slug': 'victor-jetspeed-s12',
        'price': 3900000,
        'sale_price': None,
        'brand': 'Victor',
        'weight': '80g',
        'material': 'High Resilience Graphite + Nano Fortify',
        'is_featured': False,
        'stock': 16,
        'image': 'products/victor_thruster_k9900.png',
        'description': 'Victor Jetspeed S12 tap trung vao toc do. Than vot cung, mat vot nho giup tang su linh hoat. Vot duoc nhieu van dong vien chuyen nghiep su dung.'
    },
    
    # Giay Cau Long - them 3 san pham
    {
        'category': 'giay-cau-long',
        'name': 'Yonex Power Cushion 88D',
        'slug': 'yonex-power-cushion-88d',
        'price': 3200000,
        'sale_price': 2890000,
        'brand': 'Yonex',
        'weight': '310g',
        'material': 'Synthetic Leather + Mesh',
        'is_featured': True,
        'stock': 25,
        'image': 'products/yonex_shoes_red.png',
        'description': 'Yonex Power Cushion 88D voi cong nghe dem Power Cushion+ moi nhat. Tang 28% hap thu chan dong, 12% nang luong hoi phuc. De cao su khong de lai vet.'
    },
    {
        'category': 'giay-cau-long',
        'name': 'Li-Ning Saga Pro',
        'slug': 'li-ning-saga-pro',
        'price': 2400000,
        'sale_price': None,
        'brand': 'Li-Ning',
        'weight': '295g',
        'material': 'Microfiber + TPU',
        'is_featured': False,
        'stock': 30,
        'image': 'products/lining_shoes.png',
        'description': 'Li-Ning Saga Pro giay cau long chuyen nghiep. De Bounse+ cho khong gian nay len tot. Thiet ke bao chan, chong truot hieu qua.'
    },
    {
        'category': 'giay-cau-long',
        'name': 'Victor SH-P9200',
        'slug': 'victor-sh-p9200',
        'price': 2900000,
        'sale_price': 2500000,
        'brand': 'Victor',
        'weight': '285g',
        'material': 'PU Leather + Mesh',
        'is_featured': False,
        'stock': 20,
        'image': 'products/badminton_shoes.png',
        'description': 'Victor SH-P9200 thiet ke nhe, thoang khi. Cong nghe VSR Rubber cho do bam san tot. He thong Energymax III giup hap thu chan dong.'
    },
    
    # Quan Ao - them 4 san pham
    {
        'category': 'quan-ao',
        'name': 'Ao Yonex 10553',
        'slug': 'ao-yonex-10553',
        'price': 950000,
        'sale_price': 850000,
        'brand': 'Yonex',
        'weight': '115g',
        'material': 'Very Cool Dry Polyester',
        'is_featured': False,
        'stock': 45,
        'image': 'products/badminton_sportswear.png',
        'description': 'Ao Yonex 10553 cong nghe Very Cool Dry giup thoang khi, kho nhanh. Thiet ke phom ao rong rai, de di chuyen. Mau sac tre trung.'
    },
    {
        'category': 'quan-ao',
        'name': 'Ao Victor T-10022',
        'slug': 'ao-victor-t-10022',
        'price': 680000,
        'sale_price': None,
        'brand': 'Victor',
        'weight': '120g',
        'material': 'Polyester Interlock',
        'is_featured': False,
        'stock': 55,
        'image': 'products/badminton_sportswear.png',
        'description': 'Ao Victor T-10022 chat lieu mem mai, thoang mat. Thiet ke don gian nhung tinh te. Phu hop cho tap luyen va thi dau.'
    },
    {
        'category': 'quan-ao',
        'name': 'Quan Short Li-Ning AAPQ035',
        'slug': 'quan-short-lining-aapq035',
        'price': 420000,
        'sale_price': 380000,
        'brand': 'Li-Ning',
        'weight': '95g',
        'material': 'Polyester',
        'is_featured': False,
        'stock': 60,
        'image': 'products/badminton_sportswear.png',
        'description': 'Quan short Li-Ning AAPQ035 thoai mai, chun gian tot. Tui hai ben tien loi. Chat lieu nhe, kho nhanh.'
    },
    {
        'category': 'quan-ao',
        'name': 'Set Ao Quan Yonex 20729',
        'slug': 'set-ao-quan-yonex-20729',
        'price': 1600000,
        'sale_price': 1400000,
        'brand': 'Yonex',
        'weight': '220g',
        'material': 'Polyester Very Cool',
        'is_featured': True,
        'stock': 25,
        'image': 'products/badminton_sportswear.png',
        'description': 'Set ao quan Yonex 20729 bao gom ao va quan short. Thiet ke dong bo, phong cach chuyen nghiep. Cong nghe Very Cool cho su thoai mai.'
    },
    
    # Cau Long - them 2 san pham
    {
        'category': 'cau-long',
        'name': 'Cau Li-Ning A+60',
        'slug': 'cau-lining-a60',
        'price': 420000,
        'sale_price': None,
        'brand': 'Li-Ning',
        'weight': '5g/trai',
        'material': 'Long ngong cao cap',
        'is_featured': False,
        'stock': 90,
        'image': 'products/badminton_shuttlecock.png',
        'description': 'Cau Li-Ning A+60 long ngong cao cap, duong bay on dinh. Su dung cho tap luyen va thi dau. Do ben cao, gia hop ly.'
    },
    {
        'category': 'cau-long',
        'name': 'Cau Yonex Aerosensa 30',
        'slug': 'cau-yonex-aerosensa-30',
        'price': 550000,
        'sale_price': 490000,
        'brand': 'Yonex',
        'weight': '5g/trai',
        'material': 'Long ngong', 
        'is_featured': True,
        'stock': 70,
        'image': 'products/badminton_shuttlecock.png',
        'description': 'Cau Yonex Aerosensa 30 dong cau thi dau chinh hang. Long ngong tu nhien, bay on dinh, cam giac tot. Lua chon cua cac giai dau lon.'
    },
    
    # Phu Kien - them 4 san pham
    {
        'category': 'phu-kien',
        'name': 'Tui Vot Yonex Pro 6R',
        'slug': 'tui-vot-yonex-pro-6r',
        'price': 1200000,
        'sale_price': 1050000,
        'brand': 'Yonex',
        'weight': '1.2kg',
        'material': 'Polyester cao cap',
        'is_featured': False,
        'stock': 20,
        'image': 'products/racket_bag.png',
        'description': 'Tui vot Yonex Pro 6R dung duoc 6 vot. Ngan bao on nhiet cho cau. Nhieu ngan phu cho giay, quan ao. Day deo thoai mai.'
    },
    {
        'category': 'phu-kien',
        'name': 'Cuon Can Victor GR262',
        'slug': 'cuon-can-victor-gr262',
        'price': 95000,
        'sale_price': None,
        'brand': 'Victor',
        'weight': '8g',
        'material': 'PU cao cap',
        'is_featured': False,
        'stock': 250,
        'image': 'products/racket_bag.png',
        'description': 'Cuon can Victor GR262 chat lieu PU mem mai. Tham mo hoi tot, chong tron. Do bam cao, cam giac cam thoai mai.'
    },
    {
        'category': 'phu-kien',
        'name': 'Bang Do Mo Hoi Yonex',
        'slug': 'bang-do-mo-hoi-yonex',
        'price': 180000,
        'sale_price': 150000,
        'brand': 'Yonex',
        'weight': '50g',
        'material': 'Cotton + Polyester',
        'is_featured': False,
        'stock': 100,
        'image': 'products/racket_bag.png',
        'description': 'Bang do mo hoi Yonex bao gom 1 bang tran va 2 bang co tay. Tham mo hoi tot, co gian. Thiet ke thoi trang.'
    },
    {
        'category': 'phu-kien',
        'name': 'Vot Tap Swing Victor',
        'slug': 'vot-tap-swing-victor',
        'price': 350000,
        'sale_price': None,
        'brand': 'Victor',
        'weight': '140g',
        'material': 'Composite',
        'is_featured': False,
        'stock': 35,
        'image': 'products/mizuno_racket.png',
        'description': 'Vot tap swing Victor giup tang suc manh co tay va canh tay. Trong luong nang hon vot thuong de tap luyen. Dung cho khoi dong.'
    },
    
    # Day Cuoc - them 2 san pham
    {
        'category': 'day-cuoc',
        'name': 'Day Cuoc Victor VBS-70',
        'slug': 'day-cuoc-victor-vbs-70',
        'price': 160000,
        'sale_price': 140000,
        'brand': 'Victor',
        'weight': '12g',
        'material': 'Braided Multifilament',
        'is_featured': False,
        'stock': 120,
        'image': 'products/badminton_string.png',
        'description': 'Day cuoc Victor VBS-70 do day 0.70mm cho cam giac danh tot. Do dan hoi cao, phu hop loi choi kiem soat.'
    },
    {
        'category': 'day-cuoc',
        'name': 'Day Cuoc Li-Ning No.1',
        'slug': 'day-cuoc-lining-no1',
        'price': 190000,
        'sale_price': None,
        'brand': 'Li-Ning',
        'weight': '12g',
        'material': 'High Polymer Nylon',
        'is_featured': False,
        'stock': 100,
        'image': 'products/badminton_string.png',
        'description': 'Day cuoc Li-Ning No.1 duoc nhieu van dong vien chuyen nghiep su dung. Do ben cao, luc danh tot, phu hop tan cong.'
    },
]

print('Adding new products...')
print('')

for prod_data in new_products:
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
        print(f'[OK] Created: {prod.name}')
    else:
        print(f'[EXISTS] {prod.name}')

print('')
print('='*60)
print(f'Total products: {Product.objects.count()}')
print('='*60)
