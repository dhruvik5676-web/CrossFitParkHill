
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Reservation
from gym_classes.models import GymClass
from trainers.models import Trainer


class ReservationAPITest(TestCase):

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

        self.trainer = Trainer.objects.create(
            name='Test Trainer',
            email='trainer@example.com',
            phone='9876543210',
            specialization='CrossFit Training',
            experience=5
        )

        self.gym_class = GymClass.objects.create(
            name='Test CrossFit Class',
            description='Test class',
            trainer=self.trainer,
            duration_minutes=60,
            capacity=20,
            level='Beginner',
            schedule='2027-01-10T10:00:00+05:30',
            is_active=True
        )

        Reservation.objects.create(
            member=self.user,
            gym_class=self.gym_class,
            status='Booked'
        )

        Reservation.objects.create(
            member=self.other_user,
            gym_class=self.gym_class,
            status='Pending'
        )

    def test_member_can_view_own_reservations(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_reservations')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['member_username'],
            'testmember'
        )

    def test_member_cannot_view_other_reservations(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_reservations')
        )

        self.assertEqual(response.status_code, 200)

        for reservation in response.data:
            self.assertEqual(
                reservation['member'],
                self.user.id
            )

    def test_unauthenticated_user_cannot_view_reservations(self):
        response = self.client.get(
            reverse('api_my_reservations')
        )

        self.assertEqual(response.status_code, 403)

    def test_reservation_contains_class_and_trainer_details(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_reservations')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data[0]['gym_class_name'],
            'Test CrossFit Class'
        )
        self.assertEqual(
            response.data[0]['trainer_name'],
            'Test Trainer'
        )
