from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegistrationSerializer
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


class RegistrationView(APIView):
    """
    Handles user registration by validating input data and creating a new user.
    Accessible without authentication.
    """
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        """
        Creates a new user if the provided registration data is valid.
        Returns success or validation errors.
        """
        serializer = RegistrationSerializer(data=request.data)

        data = {}
        if serializer.is_valid():
            try:
                serializer.save()
                data = {
                    "detail": "User created successfully!",
                }
                return Response(data, status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CookieTokenObtainPairView(TokenObtainPairView):
    """
    Authenticates a user and returns JWT tokens stored as HTTP-only cookies.
    """
    authentication_classes = []
    def post(self, request, *args, **kwargs):
        """
        Validates user credentials, sets access and refresh tokens as cookies,
        and returns basic user information.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.user

        response = super().post(request, *args, **kwargs)
        refresh = response.data.get('refresh')
        access = response.data.get('access')

        response.set_cookie(
            key='access_token',
            value=access,
            httponly=True,
            samesite='Lax',
            secure=True
        )

        response.set_cookie(
            key='refresh_token',
            value=refresh,
            httponly=True,
            samesite='Lax',
            secure=True
        )

        response.data = {
            "detail": "Login successfully!",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        }
        return response

class CookieTokenRefreshView(TokenRefreshView):
    """
    Refreshes the access token using the refresh token stored in cookies.
    """
    def post(self, request, *args, **kwargs):
        """
        Generates a new access token if a valid refresh token is found in cookies.
        Returns an error if missing or invalid.
        """
        refresh_token = request.COOKIES.get('refresh_token')
        if refresh_token is None:
            return Response({"error": "Refresh Token not provided in cookies"}, status=status.HTTP_401_UNAUTHORIZED)
        serializer = self.get_serializer(data={'refresh': refresh_token})

        try:
            serializer.is_valid(raise_exception=True)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_401_UNAUTHORIZED)
        
        access_token = serializer.validated_data.get("access")

        response = Response(
            {
                "detail": "Token refreshed",
                "access": "new_access_token"
            }, status=status.HTTP_200_OK
        )

        response.set_cookie(
            key='access_token',
            value=access_token,
            httponly=True,
            secure=True,
            samesite='Lax'
        )

        return response


class LogoutView(APIView):
    """
    Logs out the authenticated user by removing all authentication cookies.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """
        Deletes access and refresh token cookies to log the user out.
        """
        response = Response({"detail": "Log-Out successfully! All Tokens will be deleted. Refresh token is now invalid."}, status=status.HTTP_200_OK)
        response.delete_cookie('access_token')
        response.delete_cookie('refresh_token')

        return response