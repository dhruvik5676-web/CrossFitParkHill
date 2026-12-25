
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient

from .models import MembershipPlan, Membership


class MembershipAPITest(TestCase):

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

        self.plan = MembershipPlan.objects.create(
            name='Basic',
            description='Basic gym membership',
            price=999,
            duration_days=30,
            is_active=True
        )

        self.membership = Membership.objects.create(
            member=self.user,
            plan=self.plan,
            start_date='2026-12-25',
            end_date='2027-01-24',
            status='Active'
        )

        Membership.objects.create(
            member=self.other_user,
            plan=self.plan,
            start_date='2026-12-25',
            end_date='2027-01-24',
            status='Active'
        )

    def test_anyone_can_view_active_membership_plans(self):
        response = self.client.get(
            reverse('api_membership_plans')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Basic')

    def test_member_can_view_own_memberships(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_memberships')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['member_username'],
            'testmember'
        )

    def test_member_cannot_view_other_member_memberships(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            reverse('api_my_memberships')
        )

        self.assertEqual(response.status_code, 200)

        for membership in response.data:
            self.assertEqual(
                membership['member'],
                self.user.id
            )

    def test_unauthenticated_user_cannot_view_my_memberships(self):
        response = self.client.get(
            reverse('api_my_memberships')
        )

        self.assertEqual(response.status_code, 403)
