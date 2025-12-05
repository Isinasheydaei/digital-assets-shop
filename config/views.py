import logging
from django.shortcuts import render
from django.http import HttpResponse



logger = logging.getLogger(__name__)

def handler403(request, exception=None):
    logger.warning(
        "HTTP 403 | path=%s | user=%s | ip=%s",
        request.path, getattr(request.user, "id", None), request.META.get("REMOTE_ADDR")
    )
    return render(request, "errors/403.html", status=403)

def handler404(request, exception=None):
    logger.warning(
        "HTTP 404 | path=%s | user=%s | ip=%s",
        request.path, getattr(request.user, "id", None), request.META.get("REMOTE_ADDR")
    )
    return render(request, "errors/404.html", status=404)

def ping_log(request):
    logging.getLogger("orders").info("PING from orders logger")
    logging.getLogger("config").info("PING from config logger")
    logging.getLogger(__name__).info("PING from __name__ = %s", __name__)
    return HttpResponse("logged")
