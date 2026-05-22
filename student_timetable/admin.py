from django.contrib import admin
from .models import ClassRoom, Subject, Teacher, TimeTable

admin.site.register(ClassRoom)
admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(TimeTable)