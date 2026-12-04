from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .models import Profile


class ProfileJWTAuthentication(JWTAuthentication):

    def get_user(self, validated_token):
        profile_id = validated_token.get('profile_id')
        if not profile_id:
            raise AuthenticationFailed(
                'Token contained no profile_id'
            )
        try:
            return Profile.objects.get(id=profile_id)
        except Profile.DoesNotExist:
            raise AuthenticationFailed(
                'Profile not found'
            )