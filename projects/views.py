from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializer import ProjectSerializer
from .models import Project
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .permissions import ProjectModelPermissions

class ProjectView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [
        IsAuthenticated,
        ProjectModelPermissions
    ]

    def get(self, request, pk=None):

        if pk is not None:
            project = get_object_or_404(Project, id=pk)
            projectserializer = ProjectSerializer(project)
            return Response(projectserializer.data, status=status.HTTP_200_OK)

        projects = Project.objects.all()
        projectserializer = ProjectSerializer(projects, many=True)
        return Response(projectserializer.data, status=status.HTTP_200_OK)

    def post(self, request):

        projecttocreate = ProjectSerializer(data=request.data)
        if projecttocreate.is_valid():
            projecttocreate.save(created_by=request.user)
            return Response(projecttocreate.data, status=status.HTTP_201_CREATED)
        return Response(projecttocreate.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):

        project = get_object_or_404(Project, id=pk)
        projectserializer = ProjectSerializer(project, data=request.data)

        if projectserializer.is_valid():
            projectserializer.save()
            return Response(projectserializer.data, status=status.HTTP_200_OK)
        return Response(projectserializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):

        project = get_object_or_404(Project, id=pk)
        projectserializer = ProjectSerializer(project, data=request.data, partial=True)

        if projectserializer.is_valid():
            projectserializer.save()
            return Response(projectserializer.data, status=status.HTTP_200_OK)
        return Response(projectserializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):

        project = get_object_or_404(Project, id=pk)
        project.delete()

        return Response({'message': 'Project Deleted Successfully'}, status=status.HTTP_200_OK)
