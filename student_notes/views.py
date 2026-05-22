from django.shortcuts import render
from .models import Note, Subject

# Show all notes
def notes_list(request):
    subject_id = request.GET.get('subject')
    
    if subject_id:
        notes = Note.objects.filter(subject_id=subject_id)
    else:
        notes = Note.objects.all()

    subjects = Subject.objects.all()

    return render(request, 'notes_list.html', {
        'notes': notes,
        'subjects': subjects
    })