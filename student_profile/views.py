from django.shortcuts import render, redirect
from .models import Student
from student_assignment.models import Assignment
from student_holidays.models import Holiday
from student_notes.models import Note
from student_notice.models import Notice

def add_student(request):

    if request.method == 'POST':

        photo = request.FILES.get('photo')

        full_name = request.POST.get('full_name')

        roll_no = request.POST.get('roll_no')

        admission_number = request.POST.get('admission_number')

        admission_year = request.POST.get('admission_year')

        status = request.POST.get('status')

        branch = request.POST.get('branch')

        course = request.POST.get('course')

        semester = request.POST.get('semester')

        Student.objects.create(

            photo=photo,
            full_name=full_name,
            roll_no=roll_no,
            admission_number=admission_number,
            admission_year=admission_year,
            status=status,
            branch=branch,
            course=course,
            semester=semester
        )

        return redirect('profile')

    return render(request, 'add_student.html')


def profile_view(request):

    student = Student.objects.last()
    total_assignments = Assignment.objects.count()
    total_notices = Notice.objects.count()
    total_notes = Note.objects.count()
    total_holidays = Holiday.objects.count()

    return render(request, 'profile.html', {
        'student': student,
        'total_assignments': total_assignments,
        'total_notices': total_notices,
        'total_notes': total_notes,
        'total_holidays': total_holidays,
    })
