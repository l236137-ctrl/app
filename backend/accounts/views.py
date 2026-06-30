from google.oauth2 import id_token
from google.auth.transport import requests as google_requests
from decouple import config
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .serializers import RegisterSerializer

def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {'refresh': str(refresh), 'access': str(refresh.access_token)}

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(get_tokens_for_user(user))
        return Response(serializer.errors, status=400)

class LoginView(APIView):
    def post(self, request):
        user = authenticate(
            username=request.data.get('username'),
            password=request.data.get('password'),
        )
        if user is None:
            return Response({'error': 'Invalid credentials'}, status=401)
        return Response(get_tokens_for_user(user))
    
    class GoogleLoginView(APIView):
    def post(self, request):
        token = request.data.get('token')
        try:
            idinfo = id_token.verify_oauth2_token(
                token, google_requests.Request(), config('GOOGLE_CLIENT_ID')
            )
        except ValueError:
            return Response({'error': 'Invalid token'}, status=400)

        email = idinfo['email']
        user, created = User.objects.get_or_create(
            username=email, defaults={'email': email}
        )
        return Response(get_tokens_for_user(user))