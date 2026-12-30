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

def is_armstrong_number(number):
    """Return True if ``number`` is an Armstrong number, else False.

    An Armstrong number equals the sum of its digits each raised to the
    power of its digit count (e.g. 153 = 1**3 + 5**3 + 3**3), so every
    single-digit number from 0 to 9 qualifies. Negative numbers are not
    Armstrong numbers. ``number`` must be an int; bool and non-int values
    raise TypeError.
    """
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be an integer")
    if number < 0:
        return False

    digits = str(number)
    power = len(digits)
    total = 0
    for digit in digits:
        total += int(digit) ** power
        if total > number:
            return False
    return total == number


class ArmstrongNumberView(APIView):
    """Check whether a number is an Armstrong number (signed-in users only)."""

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def _check(self, number):
        try:
            result = is_armstrong_number(number)
        except TypeError:
            return Response(
                {'error': 'A valid integer number is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if number < 0:
            return Response(
                {'error': 'Number must not be negative.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(
            {'number': number, 'is_armstrong_number': result},
            status=status.HTTP_200_OK,
        )

    def get(self, request):
        raw = request.query_params.get('number')
        if raw is None or raw == '':
            return Response(
                {'error': 'A number is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            number = int(raw)
        except (TypeError, ValueError):
            return Response(
                {'error': 'A valid integer number is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return self._check(number)

    def post(self, request):
        if 'number' not in request.data or request.data.get('number') in (None, ''):
            return Response(
                {'error': 'A number is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return self._check(request.data.get('number'))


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
