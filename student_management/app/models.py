from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Students(models.Model):

    name=models.CharField(max_length=100)
    email=models.EmailField()
    course=models.TextField()
    created_at=models.TextField()
    
    def __str__(self):
        return self.name
    
    
class Task(models.Model):
    status_choices = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
    ]

    student = models.ForeignKey(Students, on_delete=models.CASCADE)
    title = models.TextField()
    desc = models.TextField()
    status = models.CharField(max_length=20, choices=status_choices, default='Pending')
    due_date = models.DateField()

    def __str__(self):
        return self.title

