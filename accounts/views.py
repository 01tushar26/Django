from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
from rest_framework.permissions import AllowAny,IsAuthenticated
# Create your views here.

class ResgisterView(APIView) :

    authentication_classes =[]
    #class level permission
    permission_classes = [AllowAny]

    def post(self,request) :

        usertoregister= RegisterSerializer(data= request.data)
        if usertoregister.is_valid() :
            usertoregister.save()
            return Response(usertoregister.data,status=status.HTTP_201_CREATED)
        return Response(usertoregister.errors,status=status.HTTP_400_BAD_REQUEST)
    
class UserProfileView(APIView) :

    permission_classes = [IsAuthenticated]

    def get(self,request) :

        user = request.user
        
        return Response({ "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_staff": user.is_staff,
            "is_superuser": user.is_superuser,
            "is_active": user.is_active,
            "is_authenticated": user.is_authenticated,
                         })

