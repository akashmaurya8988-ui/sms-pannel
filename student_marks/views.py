
from django.shortcuts import redirect
from .forms import MarkForm
from .models import Mark
from django.shortcuts import render



def student_marks(request, student_id):
    marks = Mark.objects.filter(student_id=student_id)

    total = sum(m.marks for m in marks)
    count = marks.count()
    percentage = total / count if count > 0 else 0

    # Grade logic
    if percentage >= 90:
        grade = 'A+'
    elif percentage >= 75:
        grade = 'A'
    elif percentage >= 60:
        grade = 'B'
    elif percentage >= 50:
        grade = 'C'
    else:
        grade = 'Fail'

    return render(request, 'student_marks.html', {
        'marks': marks,
        'total': total,
        'percentage': percentage,
        'grade': grade
    })

def add_mark(request):
    form = MarkForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_marks')

    return render(request, 'add_mark.html', {'form': form})