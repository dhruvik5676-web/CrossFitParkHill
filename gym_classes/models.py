
from django.db import models
from trainers.models import Trainer


class GymClass(models.Model):

    LEVEL_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]

    name = models.CharField(max_length=100)

    description = models.TextField()

    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.PROTECT,
        related_name='gym_classes',
        null=True,
        blank=True
    )

    trainer_name = models.CharField(
        max_length=100,
        blank=True
    )

    duration_minutes = models.PositiveIntegerField(default=60)

    capacity = models.PositiveIntegerField(default=20)

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='Beginner'
    )

    schedule = models.DateTimeField()

    is_active = models.BooleanField(default=True)

    # Weekly recurrence settings
    repeat_weekly = models.BooleanField(
        default=False,
        help_text="Automatically generate this class every week."
    )

    repeat_until = models.DateField(
        null=True,
        blank=True,
        help_text="Last date for generating weekly classes. Leave blank for no end date."
    )

    # Connect generated sessions to their original class
    generated_from = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='generated_sessions'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
