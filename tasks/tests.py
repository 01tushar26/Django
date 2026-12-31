from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from django.test import SimpleTestCase
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .bubble_sort import bubble_sort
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


class BubbleSortTests(SimpleTestCase):
    def test_mixed_up_list_is_sorted(self):
        self.assertEqual(bubble_sort([5, 2, 9, 1, 7]), [1, 2, 5, 7, 9])

    def test_already_sorted_list(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_backwards_list_is_sorted(self):
        self.assertEqual(bubble_sort([4, 3, 2, 1]), [1, 2, 3, 4])

    def test_empty_list(self):
        self.assertEqual(bubble_sort([]), [])

    def test_single_item_list(self):
        self.assertEqual(bubble_sort([42]), [42])

    def test_repeated_items(self):
        self.assertEqual(bubble_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negative_numbers(self):
        self.assertEqual(bubble_sort([0, -3, 5, -1, 2]), [-3, -1, 0, 2, 5])

    def test_original_list_is_unchanged(self):
        original = [5, 2, 9, 1, 7]
        result = bubble_sort(original)

        self.assertEqual(result, [1, 2, 5, 7, 9])
        self.assertEqual(original, [5, 2, 9, 1, 7])
        self.assertIsNot(result, original)
