from django.urls import path
from . import views

urlpatterns = [

    path('add-student/', views.add_student, name='add_student'),

    path('profile/', views.profile_view, name='profile'),

]