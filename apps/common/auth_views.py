from drf_spectacular.utils import extend_schema, OpenApiResponse
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


@extend_schema(
    summary="Obtain JWT token",
    description="""
    Authenticate with username and password to receive JWT access and refresh tokens.
    
    **Request Body:**
    - `username`: Your username
    - `password`: Your password
    
    **Response:**
    - `access`: JWT access token (valid for 1 hour) - use this in Authorization header: `Bearer <access>`
    - `refresh`: JWT refresh token (valid for 7 days) - use this to get a new access token when it expires
    
    **Example Usage:**
    ```bash
    curl -X POST /api/token/ \\
      -H "Content-Type: application/json" \\
      -d '{"username": "your_username", "password": "your_password"}'
    ```
    
    Then use the access token:
    ```bash
    curl -X GET /api/documents/ \\
      -H "Authorization: Bearer <access_token>"
    ```
    """,
    tags=["Authentication"],
    request=TokenObtainPairSerializer,
    responses={
        200: OpenApiResponse(
            response=TokenObtainPairSerializer,
            description="Successfully authenticated. Returns access and refresh tokens.",
        ),
        401: OpenApiResponse(
            description="Invalid credentials",
            examples={"application/json": {"detail": "No active account found with the given credentials"}},
        ),
    },
)
class CustomTokenObtainPairView(TokenObtainPairView):
    """Custom JWT token obtain view with enhanced Swagger documentation."""
    pass


@extend_schema(
    summary="Refresh JWT token",
    description="""
    Use your refresh token to obtain a new access token.
    
    **Request Body:**
    - `refresh`: Your refresh token (obtained from /api/token/)
    
    **Response:**
    - `access`: New JWT access token (valid for 1 hour)
    
    **When to use:**
    - When your access token expires (after 1 hour)
    - To rotate tokens for security
    
    **Example Usage:**
    ```bash
    curl -X POST /api/token/refresh/ \\
      -H "Content-Type: application/json" \\
      -d '{"refresh": "<your_refresh_token>"}'
    ```
    """,
    tags=["Authentication"],
    responses={
        200: OpenApiResponse(
            description="Successfully refreshed. Returns new access token.",
            examples={
                "application/json": {
                    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
                }
            },
        ),
        401: OpenApiResponse(
            description="Invalid or expired refresh token",
            examples={"application/json": {"detail": "Token is invalid or expired"}},
        ),
    },
)
class CustomTokenRefreshView(TokenRefreshView):
    """Custom JWT token refresh view with enhanced Swagger documentation."""
    pass

