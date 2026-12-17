from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer) :

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'status',
            'created_by',
            'assigned_to'
        ]

        read_only_fields = ['id','created_by']
        
