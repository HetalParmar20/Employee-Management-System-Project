from django.db import models

# Create your models here.
class Employee(models.Model):
    empname = models.CharField(max_length=50)
    gender = models.CharField(max_length=50)
    dob = models.DateField()
    email = models.EmailField(max_length=50)
    contact = models.CharField(max_length=30)
    address = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    salary = models.CharField(max_length=50)
    photo = models.ImageField(upload_to="app/emp_image")