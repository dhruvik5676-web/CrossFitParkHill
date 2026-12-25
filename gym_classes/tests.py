
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import GymClass
from trainers.models import Trainer


class GymClassAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.trainer = Trainer.objects.create(
            name='Test Trainer',
            email='testtrainer@example.com',
            phone='9876543210',
            specialization='CrossFit Training',
            experience=5,
            bio='Test trainer'
        )

        GymClass.objects.create(
            name='Test CrossFit Class',
            description='Test class description',
            trainer=self.trainer,
            duration_minutes=60,
            capacity=20,
            level='Beginner',
            schedule='2027-01-10T10:00:00+05:30',
            is_active=True
        )

        GymClass.objects.create(
            name='Inactive Class',
            description='Inactive test class',
            trainer=self.trainer,
            duration_minutes=45,
            capacity=15,
            level='Intermediate',
            schedule='2027-01-11T10:00:00+05:30',
            is_active=False
        )

    def test_anyone_can_view_active_classes(self):
        response = self.client.get(
            reverse('api_gym_classes')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['name'],
            'Test CrossFit Class'
        )

    def test_inactive_classes_are_not_displayed(self):
        response = self.client.get(
            reverse('api_gym_classes')
        )

        self.assertEqual(response.status_code, 200)

        class_names = [
            gym_class['name'] for gym_class in response.data
        ]

        self.assertNotIn('Inactive Class', class_names)

    def test_trainer_information_is_displayed(self):
        response = self.client.get(
            reverse('api_gym_classes')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data[0]['trainer_name'],
            'Test Trainer'
        )
