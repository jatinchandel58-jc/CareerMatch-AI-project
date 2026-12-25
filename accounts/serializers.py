
from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User

        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "password",
        ]

    def create(self, validated_data):

        password = validated_data.pop("password")

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        return user


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    username_field = "email"

    @classmethod
    def get_token(cls, user):

        token = super().get_token(user)

        token["email"] = user.email
        token["first_name"] = user.first_name

        return token
    

class LogoutSerializer(serializers.Serializer):

    refresh = serializers.CharField()

    def validate(self, attrs):

        self.token = attrs["refresh"]
        return attrs

    def save(self, **kwargs):

        try:
            token = RefreshToken(self.token)
            token.blacklist()

        except Exception:
            raise serializers.ValidationError(
                {"refresh": "Invalid or expired refresh token"}
            )

class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "profile_picture",
            "bio",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "email",
            "created_at",
        ]

class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(
        write_only=True
    )

    new_password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    def validate_old_password(self, value):

        user = self.context["request"].user

        if not user.check_password(value):
            raise serializers.ValidationError(
                "Old password is incorrect"
            )

        return value

    def validate_new_password(self, value):

        if not any(char.isupper() for char in value):
            raise serializers.ValidationError(
                "Password must contain an uppercase letter"
            )

        if not any(char.islower() for char in value):
            raise serializers.ValidationError(
                "Password must contain a lowercase letter"
            )

        if not any(char.isdigit() for char in value):
            raise serializers.ValidationError(
                "Password must contain a number"
            )

        if not any(not char.isalnum() for char in value):
            raise serializers.ValidationError(
                "Password must contain a special character"
            )

        return value