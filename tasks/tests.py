from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Task
from .palindrome import is_palindrome_number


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


class PalindromeNumberTests(APITestCase):
    def test_palindrome_numbers(self):
        for value in (121, 0, 7, 1221, 12321):
            self.assertTrue(is_palindrome_number(value), value)

    def test_non_palindrome_numbers(self):
        for value in (123, 10, 100, -121):
            self.assertFalse(is_palindrome_number(value), value)

    def test_string_number(self):
        self.assertTrue(is_palindrome_number("121"))
        self.assertFalse(is_palindrome_number("123"))

    def test_invalid_entries_raise(self):
        for value in (None, "", "abc", "12a", [], {}, True, 12.5):
            with self.assertRaises((TypeError, ValueError), msg=repr(value)):
                is_palindrome_number(value)


class PalindromeViewTests(APITestCase):
    def test_post_palindrome_returns_yes(self):
        response = self.client.post("/api/v1/tasks/palindrome", {"number": 121}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["is_palindrome"])
        self.assertEqual(response.data["result"], "yes")

    def test_post_non_palindrome_returns_no(self):
        response = self.client.post("/api/v1/tasks/palindrome", {"number": 123}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(response.data["is_palindrome"])
        self.assertEqual(response.data["result"], "no")

    def test_post_negative_number_is_not_palindrome(self):
        response = self.client.post("/api/v1/tasks/palindrome", {"number": -121}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(response.data["is_palindrome"])

    def test_missing_number_returns_400(self):
        response = self.client.post("/api/v1/tasks/palindrome", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)

    def test_invalid_number_returns_400(self):
        for payload in ({"number": "abc"}, {"number": ""}, {"number": None}):
            response = self.client.post("/api/v1/tasks/palindrome", payload, format="json")
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST, payload)
            self.assertIn("error", response.data)

    def test_get_palindrome(self):
        response = self.client.get("/api/v1/tasks/palindrome?number=121")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["is_palindrome"])
