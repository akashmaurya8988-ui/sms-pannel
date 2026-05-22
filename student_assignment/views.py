from django.shortcuts import get_object_or_404, redirect, render

from .form import SubmissionForm
from .models import Assignment, Student

# View all assignments
def assignment_list(request):
    assignments = Assignment.objects.all()
    student = Student.objects.first()
    return render(
        request,
        'assignment_list.html',
        {'assignments': assignments, 'student': student},
    )


# Submit assignment
def submit_assignment(request, assignment_id, student_id):
    assignment = get_object_or_404(Assignment, id=assignment_id)
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignment
            submission.student = student
            submission.save()
            return redirect('assignment_list')
    else:
        form = SubmissionForm()

    return render(
        request,
        'submit_assignment.html',
        {'form': form, 'assignment': assignment, 'student': student},
    )
