from django.shortcuts import render, get_object_or_404
from .models import Product
from .forms import ProductSearchForm
from coupons.forms import CouponApplyForm


def product_list(request):
    products = Product.objects.filter(is_active=True)
    form = ProductSearchForm(request.GET or None)

    if form.is_valid():
        q = form.cleaned_data.get('q')
        file_type = form.cleaned_data.get('file_type')

        if q:
            products = products.filter(title__icontains=q)
        if file_type:
            products = products.filter(file_type=file_type)

    context = {
        'products': products,
        'search_form': form,
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    coupon_form = CouponApplyForm()  # فرم ورودی کد تخفیف

    return render(request, 'products/product_detail.html', {
        'product': product,
        'coupon_form': coupon_form,
    })
