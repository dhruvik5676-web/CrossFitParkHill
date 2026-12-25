
from datetime import date, timedelta

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import generics, permissions

from .models import MembershipPlan, Membership
from .serializers import (
    MembershipPlanSerializer,
    MembershipSerializer,
)


# WEBSITE: MEMBERSHIP PLAN LIST
def membership_list(request):
    plans = MembershipPlan.objects.filter(
        is_active=True
    ).order_by('price')

    return render(request, 'memberships/membership_list.html', {
        'plans': plans
    })


# WEBSITE: SUBSCRIBE MEMBERSHIP
@login_required
def subscribe_membership(request, plan_id):

    if request.method != 'POST':
        return redirect('membership_list')

    plan = get_object_or_404(
        MembershipPlan,
        id=plan_id,
        is_active=True
    )

    existing_membership = Membership.objects.filter(
        member=request.user,
        status='Active',
        end_date__gte=date.today()
    ).first()

    if existing_membership and not request.user.is_superuser:
        messages.warning(
            request,
            f'You already have an active {existing_membership.plan.name} membership. '
            'You cannot subscribe again until it expires.'
        )
        return redirect('membership_list')

    start_date = date.today()
    end_date = start_date + timedelta(days=plan.duration_days)

    Membership.objects.create(
        member=request.user,
        plan=plan,
        start_date=start_date,
        end_date=end_date,
        status='Active'
    )

    messages.success(
        request,
        f'Congratulations! Your {plan.name} membership is activated.'
    )

    return redirect('membership_list')


# WEBSITE: MY MEMBERSHIP
@login_required
def my_membership(request):

    memberships = Membership.objects.filter(
        member=request.user
    ).select_related('plan').order_by('-created_at')

    return render(request, 'memberships/my_membership.html', {
        'memberships': memberships
    })


# API: LIST ACTIVE MEMBERSHIP PLANS
class MembershipPlanListAPI(generics.ListAPIView):

    queryset = MembershipPlan.objects.filter(
        is_active=True
    ).order_by('price')

    serializer_class = MembershipPlanSerializer
    permission_classes = [permissions.AllowAny]


# API: LIST LOGGED-IN USER'S MEMBERSHIPS
class MyMembershipListAPI(generics.ListAPIView):

    serializer_class = MembershipSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Membership.objects.filter(
            member=self.request.user
        ).select_related('member', 'plan').order_by('-created_at')
