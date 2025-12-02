import rest_framework.serializers as serializers
from .models import BlogUser

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogUser
        fields = ('username', 'email', 'is_editor', 'is_writer', 'is_superuser')

class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogUser
        fields = ('username', 'email', 'is_editor', 'is_writer', 'is_superuser', 'password')

    def save(self):
        username = self.validated_data['username']
        email = self.validated_data['email']
        password = self.validated_data['password']

        if BlogUser.objects.filter(username=username).exists():
            raise serializers.ValidationError({'Username': 'Validation error - Username already exists'})

        is_editor = self.validated_data['is_editor']
        is_writer = self.validated_data['is_writer']
        is_superuser = self.validated_data['is_superuser']
        user = BlogUser.objects.create(username=username, email=email, is_editor=is_editor, is_writer=is_writer, is_superuser=is_superuser)
        user.set_password(password)
        user.save()
        return user