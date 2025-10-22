from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=10)
    subject = models.CharField(max_length=100)
    
    def __str__(self):  # SHOW THE CLASS ON ADMIN PANEL
        return self.name
    
class Teacher(models.Model):
    name_teacher = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    
    def __str__(self):  # SHOW THE CLASS ON ADMIN PANEL
        return self.name_teacher