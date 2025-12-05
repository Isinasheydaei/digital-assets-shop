# accounts/signals.py
import logging
from django.contrib.auth.signals import user_logged_in, user_logged_out, user_login_failed
from django.dispatch import receiver

logger = logging.getLogger(__name__)

@receiver(user_logged_in)
def on_login(sender, request, user, **kwargs):
    logger.info("Auth | login success | user=%s ip=%s", user.id, request.META.get('REMOTE_ADDR'))

@receiver(user_logged_out)
def on_logout(sender, request, user, **kwargs):
    uid = getattr(user, "id", None)
    logger.info("Auth | logout | user=%s ip=%s", uid, request.META.get('REMOTE_ADDR'))

@receiver(user_login_failed)
def on_login_failed(sender, credentials, request, **kwargs):
    logger.warning("Auth | login failed | username=%s ip=%s",
                   credentials.get("username"), request.META.get('REMOTE_ADDR') if request else None)
