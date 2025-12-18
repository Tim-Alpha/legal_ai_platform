from django.db import connections
from django.db.utils import OperationalError
from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.views import APIView


@extend_schema(
    summary="Health check",
    description="Check the health status of the API and database connection. Returns 200 if healthy, 503 if database is unavailable.",
    tags=["Health"],
    responses={
        200: {
            "description": "Service is healthy",
            "content": {
                "application/json": {
                    "example": {"status": "ok", "database": True}
                }
            },
        },
        503: {
            "description": "Service is degraded (database unavailable)",
            "content": {
                "application/json": {
                    "example": {"status": "degraded", "database": False}
                }
            },
        },
    },
)
class HealthCheckView(APIView):
    authentication_classes: list = []
    permission_classes: list = []

    def get(self, request, *args, **kwargs):
        db_ok = True
        try:
            connections["default"].cursor()
        except OperationalError:
            db_ok = False

        status_code = 200 if db_ok else 503
        return Response(
            {
                "status": "ok" if db_ok else "degraded",
                "database": db_ok,
            },
            status=status_code,
        )


