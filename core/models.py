from django.db import models

# class Employee(models.Model):
#     full_name = models.CharField(max_length=100)
#     position = models.CharField(max_length=100)
#     age = models.IntegerField()
#     salary = models.DecimalField(max_digits=10,decimal_places=2)

class Student(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=50)
    score = models.IntegerField()
