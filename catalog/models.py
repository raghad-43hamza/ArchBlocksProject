from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم القسم / الفرع")
    description = models.TextField(blank=True, verbose_name="الوصف")

    def __str__(self):
        return self.name

class ArchitectureBlock(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان البلوك")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='blocks', verbose_name="القسم")
    file_size = models.CharField(max_length=50, verbose_name="حجم الملف")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإضافة")

    def __str__(self):
        return self.title