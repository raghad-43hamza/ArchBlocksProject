from django.db import models
from django.conf import settings

class Block(models.Model):
    CATEGORY_CHOICES = [
        ('واجهات', 'واجهات'),
        ('إنشائي', 'إنشائي'),
        ('معماري', 'معماري'),
        ('ديكور', 'ديكور'),
    ]

    name = models.CharField(max_length=200, verbose_name="اسم البلوك")
    publisher = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="blocks", 
        verbose_name="الناشر"
    )
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name="القسم")
    rating = models.FloatField(default=5.0, verbose_name="التقييم")
    downloads = models.IntegerField(default=0, verbose_name="عدد التحميلات")
    size = models.BigIntegerField(default=1000000, verbose_name="حجم الملف")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإضافة")

    def __str__(self):
        return self.name