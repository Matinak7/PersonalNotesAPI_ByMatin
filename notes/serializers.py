from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Note





class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validatedData):
        return User.objects.create_user(
            username=validatedData["username"],
            password=validatedData["password"],
        )


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["id", "title", "content", "createdAt"]
        read_only_fields = ["id", "createdAt"]