from django.db import models
from django.conf import settings
from products.models import Product
from coupons.models import Coupon


class OrderStatus(models.TextChoices):
    PENDING = 'pending', 'در انتظار پرداخت'
    PAID = 'paid', 'پرداخت شده'
    CANCELED = 'canceled', 'لغو شده'


class Order(models.Model):
    buyer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders',
        null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=OrderStatus.choices,
        default=OrderStatus.PENDING
    )
    coupon = models.ForeignKey(
        Coupon,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='orders'
    )
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    class Meta:
        verbose_name = 'سفارش'
        verbose_name_plural = 'سفارش‌ها'
        ordering = ['-created_at']

    def __str__(self):
        return f'Order #{self.pk}'

    def recalculate_totals(self):
        from decimal import Decimal
        self.subtotal = sum(
            (item.price * item.quantity for item in self.items.all()),
            Decimal('0.00')
        )
        if self.coupon and self.coupon.is_valid():
            self.discount_amount = (self.subtotal * self.coupon.discount_percent) / Decimal('100')
        else:
            self.discount_amount = Decimal('0.00')
        self.total = self.subtotal - self.discount_amount
        self.save()


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='order_items'
    )
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # قیمت در لحظه خرید

    class Meta:
        verbose_name = 'آیتم سفارش'
        verbose_name_plural = 'آیتم‌های سفارش'

    def __str__(self):
        return f'{self.product.title} x {self.quantity}'


class Download(models.Model):
    order_item = models.ForeignKey(
        OrderItem,
        on_delete=models.CASCADE,
        related_name='downloads'
    )
    downloaded_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        verbose_name = 'دانلود'
        verbose_name_plural = 'دانلودها'
