from django.urls import path
from .views import (
    RegisterView,
    LoginView,
    DeleteUserView,
    RefreshTokenView,
    ProtectedProfileView,
    LogoutView
)
urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('delete-user/<int:user_id>/', DeleteUserView.as_view(), name='delete_user'),
    path('refresh-token/', RefreshTokenView.as_view(), name='refresh_token'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('protected-profile/', ProtectedProfileView.as_view(), name='protected_profile'),
]