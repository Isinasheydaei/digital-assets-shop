from django.contrib import admin
from .models import Order, OrderItem, Download


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'buyer', 'status', 'total', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('buyer__username', 'buyer__email')
    date_hierarchy = 'created_at'
    inlines = [OrderItemInline]


@admin.register(Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ('order_item', 'downloaded_at', 'ip_address')
    list_filter = ('downloaded_at',)
