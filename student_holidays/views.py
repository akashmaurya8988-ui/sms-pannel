from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Holiday

@login_required
def holiday_list(request):
    holidays = Holiday.objects.all().order_by('date')
    return render(request, 'holiday_list.html', {'holidays': holidays})
