from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model= User
        fields= ('id','username','email')


class SignupSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,validators=[validate_password])

    class Meta:
        model=User
        fields=('id','username','email','password')

    def validate_username(self,value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("this username is already exists")
        return value

    def validate_email(self,value):
        if value and User.objects.filter(email=value).exists():
            raise serializers.ValidationError("this email is already exist");
        return value

    def create(self,validated_data):
        return User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email',''),
            password=validated_data['password'],
        )
