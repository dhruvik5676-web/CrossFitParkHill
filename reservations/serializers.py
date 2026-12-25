
from rest_framework import serializers
from .models import Reservation


class ReservationSerializer(serializers.ModelSerializer):

    member_username = serializers.CharField(
        source='member.username',
        read_only=True
    )

    gym_class_name = serializers.CharField(
        source='gym_class.name',
        read_only=True
    )

    trainer_name = serializers.CharField(
        source='gym_class.trainer.name',
        read_only=True,
        allow_null=True
    )

    class Meta:
        model = Reservation
        fields = [
            'id',
            'member',
            'member_username',
            'gym_class',
            'gym_class_name',
            'trainer_name',
            'booking_date',
            'status',
        ]

        read_only_fields = fields
