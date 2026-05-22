from django.urls import path
from . import views

urlpatterns = [
    path('timetable/<int:class_id>/', views.timetable_view, name='timetable'),
]