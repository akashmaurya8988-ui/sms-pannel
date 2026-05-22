from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Attendance, Student
from django.db import IntegrityError

def attendance(request):
    """Display list of all students for attendance tracking."""
    students = Student.objects.all()

    context = {
        'students': students
    }

    return render(request, 'attendance.html', context)

def update_student(request, id):
    """Update student information."""
    student = Student.objects.filter(id=id).first()
    if student is None:
        messages.error(request, "Student record not found.")
        return redirect('attendance')

    if request.method == "POST":
        student.name = request.POST.get('name', '').strip()
        student.email = request.POST.get('email', '').strip()
        student.course = request.POST.get('course', '').strip()
        
        try:
            student.attendance = int(request.POST.get('attendance', 0))
        except (ValueError, TypeError):
            messages.error(request, "Invalid attendance value.")
            return render(request, 'update_student.html', {'student': student})

        student.save()
        messages.success(request, f"Student '{student.name}' updated successfully.")
        return redirect('attendance')

    context = {
        'student': student
    }

    return render(request, 'update_student.html', context)

def delete_student(request, id):
    """Delete a student record."""
    student = Student.objects.filter(id=id).first()
    if student is None:
        messages.error(request, "Student record not found.")
        return redirect('attendance')

    if request.method == "POST":
        student_name = student.name
        student.delete()
        messages.success(request, f"Student '{student_name}' deleted successfully.")
        return redirect('attendance')

    return render(request, 'delete_student.html', {'student': student})

def add_attendence(request):
    """Add attendance record for a subject with validation."""
    if request.method == 'POST':
        subject = request.POST.get('subject', '').strip()
        
        # Validate subject
        if not subject:
            messages.error(request, "Subject name is required.")
            return render(request, 'add_attendence.html')
        
        # Get and validate present count
        try:
            present = int(request.POST.get('present', 0))
            if present < 0:
                raise ValueError("Present count cannot be negative.")
        except (ValueError, TypeError) as e:
            messages.error(request, f"Invalid present count: {str(e)}")
            return render(request, 'add_attendence.html')
        
        # Get and validate absent count
        try:
            absent = int(request.POST.get('absent', 0))
            if absent < 0:
                raise ValueError("Absent count cannot be negative.")
        except (ValueError, TypeError) as e:
            messages.error(request, f"Invalid absent count: {str(e)}")
            return render(request, 'add_attendence.html')
        
        # Calculate total and handle zero division
        total = present + absent
        
        if total == 0:
            messages.error(request, "Total attendance (present + absent) must be greater than zero.")
            return render(request, 'add_attendence.html')
        
        # Calculate percentage
        percentage = (present / total) * 100
        
        try:
            Attendance.objects.create(
                subject=subject,
                present=present,
                absent=absent,
                percentage=round(percentage, 2)
            )
            messages.success(request, f"Attendance for '{subject}' recorded successfully.")
            return redirect('attendence_list')
        except IntegrityError as e:
            messages.error(request, "Error saving attendance record. Please try again.")
            return render(request, 'add_attendence.html')

    return render(request, 'add_attendence.html')


def attendence_list(request):
    """Display attendance records with filtering and sorting options."""
    attendance = Attendance.objects.all().order_by('-id')
    
    # Optional: Add search by subject
    search_query = request.GET.get('search', '')
    if search_query:
        attendance = attendance.filter(subject__icontains=search_query)
    
    context = {
        'attendance': attendance,
        'search_query': search_query
    }
    
    return render(request, 'attendence_list.html', context)
