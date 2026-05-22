from django.shortcuts import render
from .models import Notice
from datetime import date

def notice_list(request):
    today = date.today()

    notices = Notice.objects.filter(expiry_date__gte=today).order_by('-created_at')

    return render(request, 'notice_list.html', {'notices': notices})
# Create your views here.
