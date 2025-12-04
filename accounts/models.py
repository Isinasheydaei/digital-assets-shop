from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField('آدرس ایمیل', unique=True)

    is_seller = models.BooleanField(default=False, verbose_name='فروشنده است؟')
    is_buyer = models.BooleanField(default=True, verbose_name='خریدار است؟')
    email_verified = models.BooleanField(default=False, verbose_name='ایمیل تأیید شده؟')

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    def __str__(self):
        return self.username or self.email
