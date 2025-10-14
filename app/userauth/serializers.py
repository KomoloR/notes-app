from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.exceptions import ValidationError



class UserRegisterSerializer(serializers.ModelSerializer):
    id=serializers.PrimaryKeyRelatedField(read_only=True)
    username=serializers.CharField(max_length=250)
    email=serializers.EmailField()
    password=serializers.CharField(write_only=True)
    password2=serializers.CharField(write_only=True, label='Confirm password...')
    class Meta:
        model= User
        fields= ['id', 'username', 'email', 'password', 'password2',]


    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise ValidationError({'message':'Username already exists!'})
        return value
        
    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise ValidationError({'message':'Email is already taken!'})
        return value

    def validate(self, data):
        if data['password'] != data['password2'] :
            raise ValidationError({'message':'Passwords must match!'})
        return data

    def create(self, validated_data):
        validated_data.pop('password2') #i dont need this for user creation

        user=User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        user.save()

        return user

    
        

class UserLoginSerializer(serializers.ModelSerializer):
    username=serializers.CharField()
    password=serializers.CharField()

    class Meta:
        model=User 
        fields=['username', 'password']

    


