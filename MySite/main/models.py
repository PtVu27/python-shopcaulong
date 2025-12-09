from django.db import models
from django.utils import timezone

class Product(models.Model):
    # Django tự động tạo trường 'id' (Primary Key)
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.TextField() # Giả sử là ImageField
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField(default=0)
    view = models.IntegerField(default=0)

    # *** PHẦN CẦN CHỈNH SỬA ***
    class Meta:
        # Đặt tên bảng cơ sở dữ liệu là 'products'
        db_table = 'products' 
    # **************************
    def __str__(self):
        return self.name