
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Attendance


class AttendanceAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.user = User.objects.create_user(
            username='testmember',
            password='testpassword123'
        )

        self.other_user = User.objects.create_user(
            username='othermember',
            password='testpassword123'
        )

        self.attendance = Attendance.objects.create(
            member=self.user,
            attendance_date='2026-12-25',
            check_in='06:00:00',
            check_out='07:00:00',
            status='Present'
        )

        Attendance.objects.create(
            member=self.other_user,
            attendance_date='2026-12-25',
            check_in='08:00:00',
            check_out='09:00:00',
            status='Present'
        )

    def test_authenticated_member_can_view_attendance(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_attendance')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['member_username'],
            'testmember'
        )

    def test_member_cannot_view_other_member_attendance(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_attendance')
        )

        self.assertEqual(response.status_code, 200)

        for record in response.data:
            self.assertEqual(record['member'], self.user.id)

    def test_unauthenticated_user_cannot_view_attendance(self):
        response = self.client.get(
            reverse('api_my_attendance')
        )

        self.assertEqual(response.status_code, 403)
