from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework import  status
from rest_framework.exceptions import ValidationError
from .serializers import UserRegisterSerializer, UserLoginSerializer
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.permissions import IsAuthenticated


# Create your views here.
class UserRegisterAPIView(APIView):
    serializer_class=UserRegisterSerializer
    
    def post(self, request):
        serializer=UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.save()
            refresh=RefreshToken.for_user(user)
            response={
                'success':True,
                'message':'User registered successfully!',
                "tokens":{
                    'refresh': str(refresh),
                    'access': str(refresh.access_token)
                }
            }
            return Response(response, status=status.HTTP_201_CREATED)
        raise ValidationError(serializer.errors, status=status.HTTP_406_NOT_ACCEPTABLE)
    

class UserLoginAPIView(APIView):
    serializer_class=UserLoginSerializer
       
    def post(self, request):
        serializer= UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            response={
                'username':{'detail':'Object does not exist!'}
            }

            if User.objects.filter(username=request.data['username']).exists():
                user=User.objects.get(username=request.data['username'])
                refresh=RefreshToken.for_user(user)
                response={
                    'success':True,
                    'username':user.username,
                    'email':user.email,
                    'tokens':{
                        'refresh':str(refresh),
                        'access':str(refresh.access_token)
                    }
                }

                return Response(response, status=status.HTTP_200_OK)
            return Response(response, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
    


        
    

