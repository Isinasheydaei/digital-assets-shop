from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ('username', 'email', 'is_seller', 'is_buyer', 'is_staff')
    list_filter = ('is_seller', 'is_buyer', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email')
    ordering = ('username',)

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('اطلاعات شخصی', {'fields': ('first_name', 'last_name', 'email')}),
        ('نقش‌ها و دسترسی‌ها', {
            'fields': (
                'is_active', 'is_staff', 'is_superuser',
                'is_seller', 'is_buyer', 'groups', 'user_permissions'
            )
        }),
        ('تاریخ‌ها', {'fields': ('last_login', 'date_joined')}),
        ('وضعیت ایمیل', {'fields': ('email_verified',)}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_seller', 'is_buyer'),
        }),
    )
