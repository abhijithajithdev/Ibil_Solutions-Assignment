from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.parsers import JSONParser
from .models import Profile
from django.contrib.auth.hashers import check_password
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from rest_framework.permissions import AllowAny, IsAuthenticated


# Registration View
class RegisterView(APIView):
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




def get_tokens_for_profile(profile):
    refresh = RefreshToken()
    refresh['profile_id'] = profile.id
    refresh['username'] = profile.username
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }



    
class LoginView(APIView):
    parser_classes = [JSONParser]
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]
            try:
                profile = Profile.objects.get(username=username)
                if check_password(password, profile.password):
                    tokens = get_tokens_for_profile(profile)
                    return Response({
                        "message": "Login successful",
                        "access": tokens['access'],
                        "refresh": tokens['refresh'],
                        "profile_picture": request.build_absolute_uri(
                            profile.profile_picture.url
                                ) if profile.profile_picture else None
                            }, 
                    status=status.HTTP_200_OK)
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
            refresh = RefreshToken(refresh_token)
            return Response({
                "access": str(refresh.access_token)
            }, status=status.HTTP_200_OK)
        except TokenError:
            return Response({
                "message": "Invalid or expired refresh token"
            }, status=status.HTTP_401_UNAUTHORIZED)

# Delete User View
class DeleteUserView(APIView):
    def delete(self, request, user_id):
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



class ProtectedProfileView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        profile = request.user
        return Response({
            "message": "You are authenticated!",
            "username": profile.username,
            "email": profile.email
        }, status=status.HTTP_200_OK)