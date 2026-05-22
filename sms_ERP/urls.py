from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [

    path('admin/', admin.site.urls),
    path('', include('student_adminpannel.urls')),
    path('', include('student_profile.urls')),
    path('', include('student_attendence.urls')),
    path('', include('student_marks.urls')),
    path('', include('student_timetable.urls')),
    path('', include('student_holidays.urls')),
    path('', include('student_notice.urls')),
    path('', include('student_notes.urls')),
    path('', include('student_assignment.urls')),



]

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
