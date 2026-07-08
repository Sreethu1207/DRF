from django.db import models


# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=250)
    age = models.IntegerField()
    course = models.CharField(max_length=300)
    department = models.CharField(max_length=300)


class Teacher(models.Model):
    name = models.CharField(max_length=250)
    subject = models.CharField(max_length=250)
    department = models.CharField(max_length=300)


class Employee(models.Model):
    emp_name = models.CharField(max_length=200)
    emp_designation = models.CharField(max_length=300)
    emp_salary = models.IntegerField()


class Complaints(models.Model):
    name=models.CharField(max_length=200)
    subject=models.CharField(max_length=300)
    complaint=models.TextField()

