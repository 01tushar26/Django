from django.urls import path
from .views import ArmstrongNumberView, TaskView

urlpatterns = [
    path('tasks',TaskView.as_view(),name='task'),
    path('tasks/<int:pk>',TaskView.as_view(),name='task'),
    path('armstrong-number',ArmstrongNumberView.as_view(),name='armstrong-number')
]
