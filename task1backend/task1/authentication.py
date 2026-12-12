from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

from task1backend.jwt_utils import decode_token
from .models import Profile


class CustomJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return None
        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != "bearer":
            raise AuthenticationFailed("Invalid authorization header")
        token = parts[1]
        try:
            payload = decode_token(token)
            if payload.get("token_type") != "access":
                raise AuthenticationFailed("Access token required")
            profile = Profile.objects.get(id=payload["profile_id"])
        except Profile.DoesNotExist:
            raise AuthenticationFailed("Profile not found")
        except (ValueError, KeyError):
            raise AuthenticationFailed("Invalid or expired token")
        return (profile, payload)