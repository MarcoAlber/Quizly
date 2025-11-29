from rest_framework import serializers
from django.contrib.auth.models import User

class RegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration, validating username and email uniqueness.
    Creates a new User instance with a hashed password.
    """
    class Meta:
        model = User
        fields = ['username', 'password', 'email']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        """
        Ensures the username and email are not already in use.
        Raises a validation error if either exists.
        """
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError("Username is already taken.")
        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email is already registered.")
        return data
    
    def create(self, validated_data):
        """
        Creates and returns a new user with a securely hashed password.
        """
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email']
        )
        return user