from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Task


class TaskViewJWTAuthenticationTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username="taskuser", password="test-password-123"
        )
        view_task = Permission.objects.get(
            codename="view_task",
            content_type=ContentType.objects.get_for_model(Task),
        )
        self.user.user_permissions.add(view_task)
        access_token = str(RefreshToken.for_user(self.user).access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")

    def test_get_tasks_with_valid_jwt_and_permission_returns_200(self):
        response = self.client.get("/api/v1/tasks")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
