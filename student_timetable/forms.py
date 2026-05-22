from django import forms
from .models import TimeTable, ClassRoom, Subject, Teacher
from django.core.exceptions import ValidationError


class TimeTableForm(forms.ModelForm):
    """Form for creating and updating timetable entries."""
    
    class Meta:
        model = TimeTable
        fields = ['classroom', 'day', 'period', 'subject', 'teacher', 'start_time', 'end_time']
        widgets = {
            'classroom': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'day': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'period': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Period number',
                'min': '1',
                'required': True
            }),
            'subject': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'teacher': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'start_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
                'required': True
            }),
            'end_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
                'required': True
            }),
        }
        labels = {
            'classroom': 'Classroom',
            'day': 'Day',
            'period': 'Period',
            'subject': 'Subject',
            'teacher': 'Teacher',
            'start_time': 'Start Time',
            'end_time': 'End Time',
        }
    
    def clean(self):
        """Validate form data."""
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        
        # Validate end time is after start time
        if start_time and end_time:
            if end_time <= start_time:
                raise ValidationError(
                    "End time must be after start time."
                )
        
        return cleaned_data


class ClassRoomForm(forms.ModelForm):
    """Form for creating and updating classroom information."""
    
    class Meta:
        model = ClassRoom
        fields = ['name', 'capacity']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Classroom name (e.g., Class 10-A)',
                'required': True
            }),
            'capacity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Maximum number of students',
                'min': '1',
                'required': True
            }),
        }
    
    def clean_name(self):
        """Validate classroom name."""
        name = self.cleaned_data.get('name').strip()
        if not name:
            raise ValidationError("Classroom name cannot be empty.")
        return name


class SubjectForm(forms.ModelForm):
    """Form for creating and updating subject information."""
    
    class Meta:
        model = Subject
        fields = ['name', 'code', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject name',
                'required': True
            }),
            'code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject code (e.g., CS101)',
                'required': True
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Subject description (optional)',
                'rows': 4
            }),
        }


class TeacherForm(forms.ModelForm):
    """Form for creating and updating teacher information."""
    
    class Meta:
        model = Teacher
        fields = ['name', 'email', 'phone', 'specialization']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Teacher name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'teacher@example.com',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Phone number (optional)'
            }),
            'specialization': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Subject specialization (optional)'
            }),
        }
