import logging
import traceback
from time import time

from django.http import JsonResponse

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware:
    """Lightweight request/response logging for auditability."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time()
        path = request.path
        method = request.method
        user = getattr(request, "user", None)
        user_repr = getattr(user, "id", None) or "anonymous"

        response = self.get_response(request)

        duration = (time() - start) * 1000
        logger.info(
            "request %s %s user=%s status=%s duration_ms=%.2f",
            method,
            path,
            user_repr,
            getattr(response, "status_code", "unknown"),
            duration,
        )
        return response


class GlobalExceptionMiddleware:
    """
    Catch unhandled exceptions and return a safe JSON response.
    Keeps the process alive and centralises error formatting.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)
        except Exception as exc:  # noqa: BLE001
            logger.error("unhandled error: %s\n%s", exc, traceback.format_exc())
            return JsonResponse(
                {
                    "detail": "Internal server error.",
                },
                status=500,
            )


