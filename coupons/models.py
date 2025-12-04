from django.db import models


class Coupon(models.Model):
    code = models.CharField(max_length=50, unique=True, verbose_name='کد')
    discount_percent = models.PositiveIntegerField(verbose_name='درصد تخفیف')  # مثلا 10 = 10%
    valid_from = models.DateTimeField(verbose_name='معتبر از')
    valid_to = models.DateTimeField(verbose_name='معتبر تا')
    active = models.BooleanField(default=True, verbose_name='فعال است؟')
    max_uses = models.PositiveIntegerField(null=True, blank=True, verbose_name='حداکثر تعداد استفاده')
    used_count = models.PositiveIntegerField(default=0, verbose_name='تعداد استفاده شده')

    class Meta:
        verbose_name = 'کد تخفیف'
        verbose_name_plural = 'کدهای تخفیف'

    def __str__(self):
        return self.code

    def is_valid(self):
        from django.utils import timezone
        now = timezone.now()
        return (
            self.active and
            self.valid_from <= now <= self.valid_to and
            (self.max_uses is None or self.used_count < self.max_uses)
        )
