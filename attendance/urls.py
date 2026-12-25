
from django.urls import path
from . import views

urlpatterns = [
    # WEBSITE: MEMBER ATTENDANCE
    path('', views.my_attendance, name='my_attendance'),

    # API: MEMBER ATTENDANCE
    path(
        'api/my-attendance/',
        views.MyAttendanceListAPI.as_view(),
        name='api_my_attendance'
    ),
]
