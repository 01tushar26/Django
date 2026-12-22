from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializer import TaskSerializer
from .models import Task
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .permissions import TaskModelPermissions

class TaskView(APIView) :

    authentication_classes=[JWTAuthentication]
    permission_classes=[
        IsAuthenticated,
        TaskModelPermissions
    ]


    def get(self,request) :

        tasks = Task.objects.all()
        taskserializer = TaskSerializer(tasks,many=True)
        return Response(taskserializer.data,status=status.HTTP_200_OK)
    
    def post(self,request) :

        tasktocreate = TaskSerializer(data=request.data) 
        if tasktocreate.is_valid():
            tasktocreate.save()
            return Response(tasktocreate.data,status=status.HTTP_201_CREATED)
        return Response(tasktocreate.errors,status=status.HTTP_400_BAD_REQUEST)

    def put(self,request,pk) :

        task = get_object_or_404(Task,id=pk)
        taskserializer = TaskSerializer(task,data=request.data)

        if taskserializer.is_valid()  :
            taskserializer.save()
            return Response(taskserializer.data,status=status.HTTP_200_OK)
        return Response(taskserializer.errors,status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk) : 

        task = get_object_or_404(Task,id=pk)
        task.delete()

        return Response({'message':'Task Deleted Succesfully'},status=status
                        .HTTP_200_OK)
