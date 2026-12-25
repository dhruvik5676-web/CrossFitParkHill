from rest_framework import serializers
from .models import MembershipPlan, Membership


class MembershipPlanSerializer(serializers.ModelSerializer):

    class Meta:
        model = MembershipPlan
        fields = '__all__'


class MembershipSerializer(serializers.ModelSerializer):

    member_username = serializers.CharField(
        source='member.username',
        read_only=True
    )

    plan_name = serializers.CharField(
        source='plan.name',
        read_only=True
    )

    class Meta:
        model = Membership
        fields = [
            'id',
            'member',
            'member_username',
            'plan',
            'plan_name',
            'start_date',
            'end_date',
            'status',
            'created_at',
        ]
        read_only_fields = ['created_at']