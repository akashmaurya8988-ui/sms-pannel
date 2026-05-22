from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


class ClassRoom(models.Model):
    """Model for classroom information."""
    name = models.CharField(max_length=50, unique=True)
    capacity = models.IntegerField(default=30, help_text="Maximum number of students")

    class Meta:
        ordering = ['name']
        verbose_name = "Classroom"
        verbose_name_plural = "Classrooms"

    def __str__(self):
        return f"{self.name} (Capacity: {self.capacity})"


class Subject(models.Model):
    """Model for subject information."""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True, help_text="Subject code (e.g., CS101)")
    description = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['name']
        verbose_name = "Subject"
        verbose_name_plural = "Subjects"

    def __str__(self):
        return f"{self.name} ({self.code})"


class Teacher(models.Model):
    """Model for teacher information."""
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    specialization = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        ordering = ['name']
        verbose_name = "Teacher"
        verbose_name_plural = "Teachers"

    def __str__(self):
        return f"{self.name} ({self.specialization})" if self.specialization else self.name


class TimeTable(models.Model):
    """Model for timetable scheduling."""
    
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
    ]

    classroom = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name='timetable_slots')
    day = models.CharField(max_length=10, choices=DAY_CHOICES)
    period = models.IntegerField(help_text="Period number (1, 2, 3, etc.)")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='timetable_slots')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='timetable_slots')
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        ordering = ['day', 'period']
        verbose_name = "TimeTable"
        verbose_name_plural = "TimeTables"
        unique_together = ('classroom', 'day', 'period')  # Prevent duplicate slots

    def clean(self):
        """Validate timetable entry."""
        # Check if end_time is after start_time
        if self.end_time <= self.start_time:
            raise ValidationError(
                _("End time must be after start time.")
            )
        
        # Check for overlapping schedules for the same teacher
        overlapping = TimeTable.objects.filter(
            teacher=self.teacher,
            day=self.day,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
        ).exclude(id=self.id)
        
        if overlapping.exists():
            raise ValidationError(
                _("Teacher has overlapping schedule on this day and time.")
            )

    def save(self, *args, **kwargs):
        """Save timetable entry with validation."""
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.classroom.name} - {self.day} Period {self.period} - {self.subject.name}"
