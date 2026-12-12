from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.parsers import JSONParser
from .models import Profile
from django.contrib.auth.hashers import check_password
from rest_framework.permissions import AllowAny, IsAuthenticated
from task1backend.jwt_utils import (generate_access_token,generate_refresh_token,decode_token,store_refresh_token)
from task1backend.jwt_utils import rotate_refresh_token
from task1backend.jwt_utils import (validate_refresh_token,consume_refresh_token)


# Registration View
class RegisterView(APIView):
    permission_classes = [AllowAny]
    parser_classes = [MultiPartParser, FormParser]
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Registration successful"
                },
                status=status.HTTP_201_CREATED
                
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    
class LoginView(APIView):
    permission_classes = [AllowAny]
    parser_classes = [JSONParser]
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]
            try:
                profile = Profile.objects.get(username=username)
                if check_password(password, profile.password):
                    # Generate access token
                    access_token = generate_access_token(profile)

                    # Generate refresh token
                    refresh_token = generate_refresh_token(profile)

                    # Decode refresh token to get its payload
                    refresh_payload = decode_token(refresh_token)

                    # Store refresh token in Redis
                    store_refresh_token(refresh_payload)

                    return Response({
                        "message": "Login successful",
                        "access": access_token,
                        "refresh": refresh_token,
                        "profile_picture": request.build_absolute_uri(
                            profile.profile_picture.url
                        ) if profile.profile_picture else None
                    }, status=status.HTTP_200_OK)

            except Profile.DoesNotExist:
                pass

            return Response(
                {"message": "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class RefreshTokenView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):

        refresh_token = request.data.get('refresh')

        if not refresh_token:
            return Response({
                "message": "Refresh token is required"
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            tokens = rotate_refresh_token(refresh_token)

            return Response({
                "access": tokens["access"],
                "refresh": tokens["refresh"]
            }, status=status.HTTP_200_OK)

        except (ValueError, Profile.DoesNotExist):
            return Response({
                "message": "Invalid or expired refresh token"
            }, status=status.HTTP_401_UNAUTHORIZED)

class DeleteUserView(APIView):
    permission_classes = [IsAuthenticated]
    def delete(self, request, user_id):
        if request.user.id != user_id:
            return Response(
                {"message": "You can only delete your own account"},
                status=status.HTTP_403_FORBIDDEN
            )
        try:
            user = Profile.objects.get(id=user_id)
            user.delete()
            return Response(
                {"message": "User deleted successfully"},
                status=status.HTTP_200_OK
            )
        except Profile.DoesNotExist:
            return Response(
                {"message": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )


class LogoutView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response(
                {"message": "Refresh token is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        try:
            payload = validate_refresh_token(refresh_token)
            consume_refresh_token(payload)
            return Response(
                {"message": "Logout successful"},
                status=status.HTTP_200_OK
            )
        except ValueError:
            return Response(
                {"message": "Invalid or expired refresh token"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        
class ProtectedProfileView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        profile = request.user
        return Response({
            "message": "You are authenticated!",
        }, status=status.HTTP_200_OK)