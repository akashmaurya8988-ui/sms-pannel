from django.urls import path
from . import views

urlpatterns = [
    path('assignments/', views.assignment_list, name='assignment_list'),
    path('submit/<int:assignment_id>/<int:student_id>/', views.submit_assignment, name='submit_assignment'),
]