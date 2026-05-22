from django.urls import path
from . import views

urlpatterns = [

    path('add-attendence/', views.add_attendence,
         name='add_attendence'),

    path('attendence-list/', views.attendence_list,
         name='attendence_list'),

    path('student-attendance/', views.attendance, name='attendance'),

    path('update/<int:id>/', views.update_student, name='update_student'),

    path('delete/<int:id>/', views.delete_student, name='delete_student'),

]   
