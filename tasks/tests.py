from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Task
from .views import is_armstrong_number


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


class ArmstrongNumberLogicTests(APITestCase):
    def test_known_armstrong_numbers(self):
        for number in (153, 370, 371, 9474):
            self.assertTrue(is_armstrong_number(number), number)

    def test_non_armstrong_numbers(self):
        for number in (10, 154):
            self.assertFalse(is_armstrong_number(number), number)

    def test_every_single_digit_number_is_armstrong(self):
        for number in range(10):
            self.assertTrue(is_armstrong_number(number), number)

    def test_negative_and_non_integer_values(self):
        self.assertFalse(is_armstrong_number(-153))
        with self.assertRaises(TypeError):
            is_armstrong_number("153")
        with self.assertRaises(TypeError):
            is_armstrong_number(True)


class ArmstrongNumberViewTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username="armstronguser", password="test-password-123"
        )
        access_token = str(RefreshToken.for_user(self.user).access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")

    def test_armstrong_number_returns_200_and_true(self):
        response = self.client.post(
            "/api/v1/armstrong-number", {"number": 153}, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["number"], 153)
        self.assertTrue(response.data["is_armstrong_number"])

    def test_non_armstrong_number_returns_200_and_false(self):
        response = self.client.post(
            "/api/v1/armstrong-number", {"number": 154}, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(response.data["is_armstrong_number"])

    def test_missing_number_returns_400(self):
        response = self.client.post("/api/v1/armstrong-number", {}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_text_number_returns_400(self):
        response = self.client.post(
            "/api/v1/armstrong-number", {"number": "abc"}, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_negative_number_returns_400(self):
        response = self.client.post(
            "/api/v1/armstrong-number", {"number": -153}, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_unauthenticated_request_is_rejected(self):
        self.client.credentials()
        response = self.client.post(
            "/api/v1/armstrong-number", {"number": 153}, format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
