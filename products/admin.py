from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'file_type', 'price', 'seller', 'is_active', 'created_at')
    list_filter = ('file_type', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    date_hierarchy = 'created_at'

