

# Create your models here.
from django.db import models

class Student(models.Model):

    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )

    BRANCH_CHOICES = (
        ('Computer Science', 'Computer Science'),
        ('Mechanical', 'Mechanical'),
        ('Civil', 'Civil'),
        ('Electrical', 'Electrical'),
        ('Electronics', 'Electronics'),
    )

    COURSE_CHOICES = (
        ('BCA', 'BCA'),
        ('MCA', 'MCA'),
        ('B.Tech', 'B.Tech'),
        ('M.Tech', 'M.Tech'),
        ('BBA', 'BBA'),
    )

    SEMESTER_CHOICES = (
        ('1st Semester', '1st Semester'),
        ('2nd Semester', '2nd Semester'),
        ('3rd Semester', '3rd Semester'),
        ('4th Semester', '4th Semester'),
        ('5th Semester', '5th Semester'),
        ('6th Semester', '6th Semester'),
        ('7th Semester', '7th Semester'),
        ('8th Semester', '8th Semester'),
    )

    photo = models.ImageField(upload_to='student_photos/')

    full_name = models.CharField(max_length=100)

    roll_no = models.CharField(max_length=20, unique=True)

    admission_number = models.CharField(max_length=30, unique=True)

    admission_year = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Active'
    )

    branch = models.CharField(
        max_length=50,
        choices=BRANCH_CHOICES
    )

    course = models.CharField(
        max_length=50,
        choices=COURSE_CHOICES
    )

    semester = models.CharField(
        max_length=30,
        choices=SEMESTER_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name