from rest_framework import serializers
from .models import Profile
from datetime import date
from django.contrib.auth.hashers import make_password


# Login Serializer
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

class RegisterSerializer(serializers.ModelSerializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(max_length=254)
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    profile_picture = serializers.ImageField(required=False, write_only=True)
    dob = serializers.DateField(required=False)

    class Meta:
        model = Profile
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

    #username validation
    def validate_username(self, value):
        if Profile.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "*Username already exists"
            )
        if not value:
            raise serializers.ValidationError(
                "*Username is required"
            )
        if value.isdigit():
            raise serializers.ValidationError(
                "*Username cannot be entirely numeric"
            )
        if len(value) < 3:
            raise serializers.ValidationError(
                "*Username must be at least 3 characters long"
            )
        if not value.isalnum():
            raise serializers.ValidationError(
                "*Username can only contain letters and numbers"
            )
        if not value[0].isalpha():
            raise serializers.ValidationError(
                "*Username must start with a letter"
            )
        return value
    
    #email validation
    def validate_email(self, value):
        if Profile.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "*Email already  exists"
            )
        if not value:
            raise serializers.ValidationError(
                "*Email is required"
            )
        return value

    # Password validation
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': '*Passwords do not match'
            })
        return data
        
        if len(data['password']) < 8:
            raise serializers.ValidationError(
                "*Password must be at least 8 characters long"
            )
        
        special_characters = "!@#%^&*()_+"
        if not any(char in special_characters for char in data['password']):
            raise serializers.ValidationError(
            "*Password must contain at least one special character"
            )
        return data

    
    # dob validation
    def validate_dob(self, value):
        if value >= date.today():
            raise serializers.ValidationError(
                "*Date of birth must be in the past"
            )
        if value < date(2000, 1, 1):
            raise serializers.ValidationError(
                "*Date of birth must be after January 1, 2000"
            )
        return value

    # Create user and profile
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        profile_picture = validated_data.pop('profile_picture', None)
        dob = validated_data.get('dob')

        profile = Profile(
            username=validated_data['username'],
            email=validated_data['email'],
            password=make_password(validated_data['password']),
            dob=dob,
            profile_picture=profile_picture
        )
        profile.save()
        return profile

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['profile_picture']