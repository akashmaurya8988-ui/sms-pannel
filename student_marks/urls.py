from django.urls import path
from . import views

urlpatterns = [
    path('marks/<int:student_id>/', views.student_marks, name='student_marks'),
    path('add-mark/', views.add_mark, name='add_mark'),
]