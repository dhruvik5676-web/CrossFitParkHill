
from rest_framework import serializers
from .models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):

    member_username = serializers.CharField(
        source='member.username',
        read_only=True
    )

    class Meta:
        model = Attendance
        fields = [
            'id',
            'member',
            'member_username',
            'attendance_date',
            'check_in',
            'check_out',
            'status',
            'created_at',
        ]

        read_only_fields = fields
