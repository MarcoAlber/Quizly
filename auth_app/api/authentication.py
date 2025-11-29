from rest_framework_simplejwt.authentication import JWTAuthentication

class CookieJWTAuthentication(JWTAuthentication):
    """
    Custom JWT authentication class that retrieves the access token
    either from the Authorization header or from a cookie.
    """
    def authenticate(self, request):
        """
        Validates the JWT token from the header or 'access_token' cookie
        and returns the associated user if valid. Returns None if no token found.
        """
        header = self.get_header(request)
        if header is not None:
            raw_token = self.get_raw_token(header)
        else:
            raw_token = request.COOKIES.get('access_token')

            if raw_token is None:
                return None
        
        validated_token = self.get_validated_token(raw_token)
        return self.get_user(validated_token), validated_token