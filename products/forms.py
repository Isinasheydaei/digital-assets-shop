from django import forms
from .models import Product, FileType


class ProductForm(forms.ModelForm):
    """فرم ثبت/ویرایش محصول (برای استفاده بعدی؛ فعلا بیشتر در admin کار می‌کنیم)"""
    class Meta:
        model = Product
        fields = [
            'title',
            'description',
            'file_type',
            'price',
            'file',
            'image_resolution',
            'music_length',
            'pages_count',
            'is_active',
        ]


class ProductSearchForm(forms.Form):
    q = forms.CharField(label='جستجو بر اساس نام', required=False)
    file_type = forms.ChoiceField(
        label='نوع فایل',
        required=False,
        choices=[('', 'همه انواع')] + list(FileType.choices),
    )
