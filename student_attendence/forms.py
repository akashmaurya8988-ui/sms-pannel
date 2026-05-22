from django import forms
from .models import Attendance, Student
from django.core.exceptions import ValidationError


class AttendanceForm(forms.ModelForm):
    """Form for recording attendance with validation."""
    
    class Meta:
        model = Attendance
        fields = ['subject', 'present', 'absent']
        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter subject name',
                'required': True
            }),
            'present': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Number of students present',
                'min': '0',
                'type': 'number',
                'required': True
            }),
            'absent': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Number of students absent',
                'min': '0',
                'type': 'number',
                'required': True
            }),
        }
        labels = {
            'subject': 'Subject Name',
            'present': 'Present',
            'absent': 'Absent',
        }
    
    def clean(self):
        """Validate form data."""
        cleaned_data = super().clean()
        present = cleaned_data.get('present')
        absent = cleaned_data.get('absent')
        
        # Check if values are non-negative
        if present is not None and present < 0:
            self.add_error('present', 'Present count cannot be negative.')
        
        if absent is not None and absent < 0:
            self.add_error('absent', 'Absent count cannot be negative.')
        
        # Check if total is zero (preventing division by zero)
        if present is not None and absent is not None:
            total = present + absent
            if total == 0:
                raise ValidationError(
                    "Total attendance (present + absent) must be greater than zero."
                )
        
        return cleaned_data


class StudentUpdateForm(forms.ModelForm):
    """Form for updating student information."""
    
    class Meta:
        model = Student
        fields = ['name', 'email', 'course', 'attendance']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Student name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'student@example.com'
            }),
            'course': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Course name'
            }),
            'attendance': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Attendance percentage',
                'min': '0',
                'max': '100',
                'type': 'number'
            }),
        }
    
    def clean_email(self):
        """Validate email field."""
        email = self.cleaned_data.get('email')
        # Check if email already exists (excluding current instance)
        if Student.objects.filter(email=email).exclude(id=self.instance.id).exists():
            raise ValidationError("This email is already registered.")
        return email
    
    def clean_attendance(self):
        """Validate attendance percentage."""
        attendance = self.cleaned_data.get('attendance')
        if attendance is not None:
            if not (0 <= attendance <= 100):
                raise ValidationError("Attendance must be between 0 and 100.")
        return attendance
