
from django.db import models
from django.contrib.auth.models import User
from gym_classes.models import GymClass


class Reservation(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Booked', 'Booked'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
    ]

    member = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='gym_reservations'
    )

    gym_class = models.ForeignKey(
        GymClass,
        on_delete=models.CASCADE,
        related_name='reservations'
    )

    booking_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return f"{self.member.username} - {self.gym_class.name}"
