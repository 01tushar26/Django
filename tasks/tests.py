from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from django.test import SimpleTestCase
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .heap_sort import heap_sort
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


class HeapSortTests(SimpleTestCase):
    def test_empty_list(self):
        self.assertEqual(heap_sort([]), [])

    def test_single_item(self):
        self.assertEqual(heap_sort([42]), [42])

    def test_numbers_sorted_smallest_to_largest(self):
        self.assertEqual(heap_sort([5, 1, 4, 2, 3]), [1, 2, 3, 4, 5])

    def test_reverse_order(self):
        self.assertEqual(heap_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_already_sorted(self):
        self.assertEqual(heap_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_repeated_items(self):
        self.assertEqual(heap_sort([3, 1, 3, 2, 1]), [1, 1, 2, 3, 3])

    def test_negative_and_float_numbers(self):
        self.assertEqual(heap_sort([0, -2.5, 3, -1]), [-2.5, -1, 0, 3])

    def test_words_sorted_smallest_to_largest(self):
        self.assertEqual(
            heap_sort(["pear", "apple", "orange"]),
            ["apple", "orange", "pear"],
        )

    def test_original_list_unchanged(self):
        original = [5, 1, 4, 2, 3]
        heap_sort(original)

        self.assertEqual(original, [5, 1, 4, 2, 3])
