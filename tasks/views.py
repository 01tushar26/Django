from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializer import TaskSerializer
from .models import Task
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .palindrome import is_palindrome_number
from .permissions import TaskModelPermissions

class PalindromeView(APIView):
    """Check whether a number is a palindrome.

    Accepts POST JSON ``{"number": 121}`` (also ``value``/``n`` keys)
    or GET ``?number=121``. Returns a clear yes/no answer, or a 400
    error for missing/non-number entries.
    """

    authentication_classes = []
    permission_classes = [AllowAny]

    def _extract_number(self, request):
        if request.method == "GET":
            return request.query_params.get("number")
        data = request.data
        if isinstance(data, dict):
            for key in ("number", "value", "n"):
                if key in data and data[key] is not None:
                    return data[key]
            return None
        return data

    def _check(self, request):
        number = self._extract_number(request)
        if number is None or (isinstance(number, str) and not number.strip()):
            return Response(
                {"error": "A number is required. Please provide a 'number' value."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            result = is_palindrome_number(number)
        except (TypeError, ValueError) as exc:
            return Response(
                {"error": str(exc) or "Invalid number: please provide a number."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(
            {
                "number": number if isinstance(number, int) and not isinstance(number, bool) else str(number).strip() if isinstance(number, str) else number,
                "is_palindrome": result,
                "palindrome": result,
                "result": "yes" if result else "no",
                "message": "yes" if result else "no",
            },
            status=status.HTTP_200_OK,
        )

    def get(self, request):
        return self._check(request)

    def post(self, request):
        return self._check(request)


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
