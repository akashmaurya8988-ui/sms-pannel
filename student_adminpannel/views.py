from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from student_assignment.models import Assignment
from student_notice.models import Notice
from student_holidays.models import Holiday
from student_marks.models import Student
from student_notes.models import Note


def user_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('admin_dashboard')

        messages.error(request, 'Login failed. Please register first.')
        return redirect('register')

    return render(request, 'login.html')


def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not password or not confirm_password:
            messages.error(request, 'Username and password are required.')
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'This username is already taken.')
        else:
            user = User.objects.create_user(username=username, password=password, email=email)
            user.first_name = full_name
            user.save()
            messages.success(request, 'Registration successful. Please login.')
            return redirect('login')

    return render(request, 'register.html')


@login_required
def admin_dashboard(request):
    total_students = Student.objects.count()
    total_assignments = Assignment.objects.count()
    total_notices = Notice.objects.count()
    total_notes = Note.objects.count()
    total_holidays = Holiday.objects.count()

    notices = Notice.objects.all()[:5]
    assignments = Assignment.objects.all()[:5]

    return render(request, 'admin_dashboard.html', {
        'total_students': total_students,
        'total_assignments': total_assignments,
        'total_notices': total_notices,
        'total_notes': total_notes,
        'total_holidays': total_holidays,
        'notices': notices,
        'assignments': assignments,
        'students': Student.objects.all(),
    })
