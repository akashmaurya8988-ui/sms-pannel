from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Attendance(models.Model):
    """Model for tracking subject attendance."""
    
    subject = models.CharField(
        max_length=100,
        help_text="Name of the subject"
    )
    present = models.IntegerField(
        validators=[MinValueValidator(0)],
        help_text="Number of students present"
    )
    absent = models.IntegerField(
        validators=[MinValueValidator(0)],
        help_text="Number of students absent"
    )
    percentage = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Attendance percentage (0-100)"
    )

    class Meta:
        ordering = ['-id']
        verbose_name = "Attendance"
        verbose_name_plural = "Attendances"

    def __str__(self):
        return f"{self.subject} - {self.percentage}%"

    @property
    def total_students(self):
        """Calculate total number of students."""
        return self.present + self.absent

    @property
    def get_status(self):
        """Get attendance status based on percentage."""
        if self.percentage >= 75:
            return "Good"
        elif self.percentage >= 50:
            return "Moderate"
        else:
            return "Poor"


class Student(models.Model):
    """Model for student information."""
    
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    attendance = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Attendance percentage"
    )

    class Meta:
        ordering = ['name']
        verbose_name = "Student"
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.name} ({self.course})"

    @property
    def get_status(self):
        """Get student attendance status."""
        if self.attendance >= 75:
            return "Regular"
        elif self.attendance >= 50:
            return "Irregular"
        else:
            return "Poor Attendance"

        