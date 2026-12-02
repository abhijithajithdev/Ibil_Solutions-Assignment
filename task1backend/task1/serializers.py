from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile
from datetime import date

# Login Serializer
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

class RegisterSerializer(serializers.ModelSerializer):

    confirm_password = serializers.CharField(write_only=True)
    profile_picture = serializers.ImageField(required=False, write_only=True)
    dob = serializers.DateField(required=False)

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'confirm_password',
            'profile_picture',
            'dob'
        ]

        extra_kwargs = {
            'password': {'write_only': True}
        }

    # Password validation
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError(
                "Passwords do not match"
            )
        return data

    
    # dob validation
    def validate_dob(self, value):
        if value >= date.today():
            raise serializers.ValidationError(
                "Date of birth must be in the past"
            )
        return value

    # Create user and profile
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        profile_picture = validated_data.pop('profile_picture', None)
        dob = validated_data.pop('dob', None)

        user = User.objects.create_user(**validated_data)

        profile = Profile(
            user=user,
            dob=dob,
            profile_picture=profile_picture
        )

        profile.save()

        return user
def create(self, validated_data):
    validated_data.pop('confirm_password')
    profile_picture = validated_data.pop('profile_picture', None)
    dob = validated_data.pop('dob', None)
    user = User.objects.create_user(**validated_data)
    profile = Profile(
            user=user,
            dob=dob,
            profile_picture=profile_picture
        )
    profile.save()
    return user


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['profile_picture']