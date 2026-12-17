from django.db import models
from django.conf import settings

# Create your models here.
class Task(models.Model) :

     STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

     title = models.CharField(max_length=255)
     descriptions = models.TextField(null=True,blank=True)
     status = models.CharField(
          max_length=20,
          choices=STATUS_CHOICES,
          default='pending'
     )

     created_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='created_task'
     )

     assigned_to = models.ForeignKey(
          'accounts.User',
          on_delete=models.SET_NULL,
          related_name='assigned_task',
          blank=True,
          null=True
     )

     class Meta:
        permissions = [
            ("assign_task", "Can assign task to users"),
        ]

     def _str_(self) :
      return self.title


    
