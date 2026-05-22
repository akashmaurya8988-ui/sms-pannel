from django.shortcuts import render
from django.contrib import messages
from .models import TimeTable, ClassRoom
from django.db.models import Q


def timetable_view(request, class_id):
    """
    Display the timetable for a specific classroom.
    Organized by day and period with teacher information.
    """
    classroom = ClassRoom.objects.filter(id=class_id).first()
    if classroom is None:
        context = {
            'classroom': None,
            'requested_class_id': class_id,
            'classrooms': ClassRoom.objects.all(),
            'timetable': [],
            'organized_timetable': {},
            'days': []
        }
        return render(request, 'timetable.html', context)

    timetable = TimeTable.objects.filter(classroom_id=class_id).order_by('day', 'period')
    
    # Group by day for better organization
    days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    organized_timetable = {}
    
    for day in days_order:
        organized_timetable[day] = timetable.filter(day=day)
    
    context = {
        'classroom': classroom,
        'timetable': timetable,
        'organized_timetable': organized_timetable,
        'days': days_order
    }
    
    return render(request, 'timetable.html', context)


def all_timetables(request):
    """
    Display timetables for all classrooms with filtering options.
    Allows users to filter by classroom.
    """
    classrooms = ClassRoom.objects.all()
    selected_classroom = request.GET.get('classroom')
    
    timetable_data = {}
    
    if selected_classroom:
        try:
            classroom = ClassRoom.objects.get(id=selected_classroom)
            timetable_data[classroom] = TimeTable.objects.filter(
                classroom_id=selected_classroom
            ).order_by('day', 'period')
        except ClassRoom.DoesNotExist:
            messages.error(request, "Classroom not found.")
    else:
        # Show all classrooms' timetables
        for classroom in classrooms:
            timetable_data[classroom] = TimeTable.objects.filter(
                classroom_id=classroom.id
            ).order_by('day', 'period')
    
    context = {
        'classrooms': classrooms,
        'timetable_data': timetable_data,
        'selected_classroom': selected_classroom
    }
    
    return render(request, 'all_timetables.html', context)


def classroom_timetable(request):
    """
    Display classroom selection page to view specific classroom timetable.
    """
    classrooms = ClassRoom.objects.all()
    
    context = {
        'classrooms': classrooms
    }
    
    return render(request, 'classroom_selection.html', context)
