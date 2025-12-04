from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.http import FileResponse, Http404
from django.db import transaction

from .models import Order, OrderItem, Download, OrderStatus
from products.models import Product
from coupons.models import Coupon
from coupons.forms import CouponApplyForm


@require_POST
def order_create(request, product_id):
    """ثبت سفارش برای یک محصول (فعلاً پرداخت را موفق فرض می‌کنیم)"""
    product = get_object_or_404(Product, pk=product_id, is_active=True)

    form = CouponApplyForm(request.POST)
    coupon = None
    if form.is_valid() and form.cleaned_data['code']:
        code = form.cleaned_data['code']
        try:
            coupon = Coupon.objects.get(code__iexact=code, active=True)
            if not coupon.is_valid():
                coupon = None
        except Coupon.DoesNotExist:
            coupon = None

    with transaction.atomic():
        order = Order.objects.create(
            buyer=request.user if request.user.is_authenticated else None,
            coupon=coupon,
            status=OrderStatus.PAID,  # فعلا فرض می‌کنیم پرداخت موفق بوده
        )
        order_item = OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            price=product.price,
        )
        order.recalculate_totals()

    return redirect('orders:order_success', order_id=order.id)


def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id, status=OrderStatus.PAID)
    return render(request, 'orders/order_success.html', {'order': order})


def order_item_download(request, order_item_id):
    order_item = get_object_or_404(OrderItem, pk=order_item_id)

    if order_item.order.status != OrderStatus.PAID:
        raise Http404("سفارش هنوز پرداخت نشده است.")

    product_file = order_item.product.file
    if not product_file:
        raise Http404("فایل موجود نیست.")

    Download.objects.create(
        order_item=order_item,
        ip_address=request.META.get('REMOTE_ADDR'),
    )

    return FileResponse(
        product_file.open('rb'),
        as_attachment=True,
        filename=product_file.name.split('/')[-1],
    )
