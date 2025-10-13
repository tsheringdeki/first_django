from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=50)
    studentID = models.CharField(max_length=8)
    age = models.IntegerField()

