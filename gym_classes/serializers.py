
from rest_framework import serializers
from .models import GymClass


class GymClassSerializer(serializers.ModelSerializer):

    trainer_name = serializers.CharField(
        source='trainer.name',
        read_only=True,
        allow_null=True
    )

    class Meta:
        model = GymClass
        fields = [
            'id',
            'name',
            'description',
            'trainer',
            'trainer_name',
            'duration_minutes',
            'capacity',
            'level',
            'schedule',
            'is_active',
            'repeat_weekly',
            'repeat_until',
            'created_at',
        ]
