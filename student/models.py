from django.db import models
from django.contrib import admin
# Create your models here.
class StudentDetail(models.Model):
    name = models.CharField(max_length=100,help_text="Enter your name")
    dob = models.DateField(help_text="Enter your DOB")
    age = models.IntegerField(help_text="Enter age between 18 and 25")
    course_name = models.CharField(max_length=100,help_text="Enter your couse name")
    department = models.CharField(max_length=100,help_text="Enter your department name")
    reg_no = models.IntegerField(help_text="Enter your reg no")

class StudentDetailAdmin(admin.ModelAdmin):
    list_display=('name','dob','age','course_name','department','reg_no')
