from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.http import FileResponse, Http404
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.contrib import messages

from .models import Order, OrderItem, Download, OrderStatus
from products.models import Product
from coupons.models import Coupon
from coupons.forms import CouponApplyForm

import logging
logger = logging.getLogger(__name__)


@require_POST
def order_create(request, product_id):
    """
    ثبت سفارش برای یک محصول (فعلاً پرداخت را موفق فرض می‌کنیم)
    - اگر کاربر لاگین باشد، سفارش به اسم او ثبت می‌شود.
    - اگر کد تخفیف معتبر وارد شود، اعمال می‌شود.
    """
    product = get_object_or_404(Product, pk=product_id, is_active=True)

    form = CouponApplyForm(request.POST)
    coupon = None
    if form.is_valid() and form.cleaned_data.get('code'):
        code = form.cleaned_data['code'].strip()
        try:
            coupon = Coupon.objects.get(code__iexact=code, active=True)
            if not coupon.is_valid():
                logger.info("Coupon | invalid-by-rules | code=%s", code)
                messages.error(request, "کد تخفیف معتبر نیست یا منقضی شده است.")
                coupon = None
            else:
                logger.info("Coupon | accepted | code=%s", code)
                messages.success(request, "کد تخفیف با موفقیت اعمال شد.")
        except Coupon.DoesNotExist:
            logger.info("Coupon | not-found | code=%s", code)
            messages.error(request, "کد تخفیف یافت نشد.")

    with transaction.atomic():
        order = Order.objects.create(
            buyer=request.user if request.user.is_authenticated else None,
            coupon=coupon,
            status=OrderStatus.PAID,  # فعلاً پرداخت را موفق فرض می‌کنیم
        )
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            price=product.price,  # قفل‌کردن قیمت لحظه خرید
        )
        order.recalculate_totals()

    logger.info(
        "Order created | id=%s buyer=%s product=%s coupon=%s total=%s",
        order.id, getattr(order.buyer, "id", None), product.id,
        coupon.code if coupon else "-", order.total
    )

    return redirect('orders:order_success', order_id=order.id)


def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id, status=OrderStatus.PAID)
    return render(request, 'orders/order_success.html', {'order': order})


@login_required
def order_item_download(request, order_item_id):
    """
    دانلود فایل فقط اگر:
      - سفارش پرداخت‌شده باشد
      - کاربرِ جاری مالک همان سفارش باشد
    """
    order_item = get_object_or_404(OrderItem, pk=order_item_id)

    if order_item.order.status != OrderStatus.PAID:
        raise Http404("سفارش هنوز پرداخت نشده است.")

    # فقط صاحب سفارش اجازه دانلود دارد
    if order_item.order.buyer_id != request.user.id:
        raise PermissionDenied("دسترسی غیرمجاز.")

    product_file = order_item.product.file
    if not product_file:
        raise Http404("فایل موجود نیست.")

    Download.objects.create(
        order_item=order_item,
        ip_address=request.META.get('REMOTE_ADDR'),
    )

    logger.info(
        "Download | order_item=%s order=%s user=%s ip=%s",
        order_item.id, order_item.order_id, request.user.id, request.META.get('REMOTE_ADDR')
    )

    return FileResponse(
        product_file.open('rb'),
        as_attachment=True,
        filename=product_file.name.split('/')[-1],
    )
