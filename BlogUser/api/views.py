from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import BlogUser
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserSerializer, RegistrationSerializer

# Create your views here.
class  LoginView(APIView):
    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')

        User = BlogUser.objects.get(username=username)
        if User.check_password(password):
            token  = RefreshToken.for_user(User)

            serializer = UserSerializer(User)
            return Response({
                "User": serializer.data,
                "Access Token": str(token.access_token),
                "Refresh Token": str(token),
            }, status=200)
        return Response({
            "error": "Invalid credentials"
        }, status=401)

class RegistrationView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = RegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token = RefreshToken.for_user(user)
            return Response({
                "User": {
                    "username": user.username,
                    "email": user.email,
                    "is_superuser": user.is_superuser,
                    "is_writer": user.is_writer,
                    "is_editor": user.is_editor,
                },
                "Access Token": str(token.access_token),
                "Refresh Token": str(token),
            })
        return Response({"error": serializer.errors}, status=400)