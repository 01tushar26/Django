from django.shortcuts import render
from django.shortcuts import get_object_or_404
from .models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
from rest_framework.permissions import AllowAny
# Create your views here.

class ResgisterView(APIView) :

    authentication_classes =[]
    permission_classes = [AllowAny]

    def post(self,request) :

        usertoregister= RegisterSerializer(data= request.data)
        if usertoregister.is_valid() :
            usertoregister.save()
            return Response(usertoregister.data,status=status.HTTP_201_CREATED)
        return Response(usertoregister.errors,status=status.HTTP_400_BAD_REQUEST)
    


