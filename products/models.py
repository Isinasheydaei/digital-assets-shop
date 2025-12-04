from django.db import models
from django.conf import settings


class FileType(models.TextChoices):
    IMAGE = 'image', 'تصویر'
    MUSIC = 'music', 'موسیقی'
    BOOK = 'book', 'کتاب'
    ARTICLE = 'article', 'مقاله'


class Product(models.Model):
    seller = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='products',
        null=True, blank=True,  # فعلاً، تا فاز ۳ که user مدل رو تعریف کنیم
    )
    title = models.CharField(max_length=255, verbose_name='عنوان')
    description = models.TextField(blank=True, verbose_name='توضیحات')
    file_type = models.CharField(
        max_length=20,
        choices=FileType.choices,
        verbose_name='نوع فایل'
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='قیمت')
    file = models.FileField(upload_to='products/files/', verbose_name='فایل')

    # فیلدهای اضافی بسته به نوع فایل (اختیاری، برای توسعه بیشتر):
    image_resolution = models.CharField(
        max_length=50, blank=True, verbose_name='رزولوشن تصویر'
    )
    music_length = models.DurationField(
        null=True, blank=True, verbose_name='مدت موسیقی'
    )
    pages_count = models.PositiveIntegerField(
        null=True, blank=True, verbose_name='تعداد صفحات (کتاب/مقاله)'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True, verbose_name='فعال است؟')

    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
