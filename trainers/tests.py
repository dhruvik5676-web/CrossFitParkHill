
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .models import Trainer


class TrainerAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()

        Trainer.objects.create(
            name='Test Trainer',
            email='testtrainer@example.com',
            phone='9876543210',
            specialization='CrossFit Training',
            experience=5,
            bio='Test trainer profile',
            is_active=True
        )

        Trainer.objects.create(
            name='Inactive Trainer',
            email='inactive@example.com',
            phone='9876543211',
            specialization='Yoga',
            experience=3,
            is_active=False
        )

    def test_anyone_can_view_active_trainers(self):
        response = self.client.get(
            reverse('api_trainers')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['name'],
            'Test Trainer'
        )

    def test_inactive_trainers_are_not_displayed(self):
        response = self.client.get(
            reverse('api_trainers')
        )

        self.assertEqual(response.status_code, 200)

        trainer_names = [
            trainer['name'] for trainer in response.data
        ]

        self.assertNotIn('Inactive Trainer', trainer_names)
