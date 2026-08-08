from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    # إضافة حقول إضافية خاصة بنظامكم
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="رقم الهاتف")
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True, verbose_name="الصورة الشخصية")
    user_type = models.CharField(
        max_length=20, 
        choices=[('engineer', 'مهندس/معماري'), ('client', 'عميل')], 
        default='engineer',
        verbose_name="نوع المستخدم"
    )

    def __str__(self):
        return self.username