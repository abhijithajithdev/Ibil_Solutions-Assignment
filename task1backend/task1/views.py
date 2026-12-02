from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.parsers import JSONParser
from .models import Profile
from django.contrib.auth.models import User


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
    
# Login View
class LoginView(APIView):
    parser_classes = [JSONParser]
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]
            user = authenticate(username=username, password=password)
            if user:
                profile = Profile.objects.get(user=user)
                return Response({
                    "message": "Login successful",
                    "profile_picture": request.build_absolute_uri(
                        profile.profile_picture.url
                    )
                }, status=status.HTTP_200_OK)
            return Response(
                {"message": "Invalid username or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Delete User View
class DeleteUserView(APIView):

    def delete(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            user.delete()
            return Response(
                {"message": "User deleted successfully"},
                status=status.HTTP_200_OK
            )
        except User.DoesNotExist:
            return Response(
                {"message": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )