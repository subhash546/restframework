from django.db import models

# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=65,blank=False)
    email=models.EmailField(unique=True)
    age=models.IntegerField(blank=False)
    course=models.TextField(max_length=200)
    joined_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name  