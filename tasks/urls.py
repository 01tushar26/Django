from django.urls import path
from .views import PalindromeView, TaskView

urlpatterns = [
    path('tasks',TaskView.as_view(),name='task'),
    path('tasks/<int:pk>',TaskView.as_view(),name='task'),
    path('tasks/palindrome',PalindromeView.as_view(),name='palindrome'),
    path('palindrome',PalindromeView.as_view(),name='palindrome-check'),
]
