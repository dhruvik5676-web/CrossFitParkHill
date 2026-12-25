
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from rest_framework import generics, permissions

from .models import Attendance
from .serializers import AttendanceSerializer


# WEBSITE: MEMBER ATTENDANCE
@login_required
def my_attendance(request):

    attendance_records = Attendance.objects.filter(
        member=request.user
    ).order_by('-attendance_date')

    context = {
        'attendance_records': attendance_records,
    }

    return render(
        request,
        'attendance/my_attendance.html',
        context
    )


# API: LOGGED-IN MEMBER ATTENDANCE
class MyAttendanceListAPI(generics.ListAPIView):

    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Attendance.objects.filter(
            member=self.request.user
        ).order_by('-attendance_date')
