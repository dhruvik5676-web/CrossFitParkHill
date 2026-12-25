
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.utils import timezone

from rest_framework import generics, permissions

from .models import Reservation
from .serializers import ReservationSerializer
from gym_classes.models import GymClass


# WEBSITE: MEMBER RESERVATION LIST
@login_required
def my_reservations(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard')

    reservations = Reservation.objects.filter(
        member=request.user
    ).select_related(
        'gym_class',
        'gym_class__trainer'
    ).order_by('-booking_date')

    return render(
        request,
        'reservations/my_reservations.html',
        {'reservations': reservations}
    )


# WEBSITE: REQUEST CLASS BOOKING
@login_required
@require_POST
def request_booking(request, class_id):

    if request.user.is_staff or request.user.is_superuser:
        messages.error(
            request,
            'Admin accounts cannot request member bookings.'
        )
        return redirect('explore_classes')

    gym_class = get_object_or_404(
        GymClass,
        id=class_id,
        is_active=True,
        schedule__gte=timezone.now()
    )

    existing_request = Reservation.objects.filter(
        member=request.user,
        gym_class=gym_class
    ).exclude(
        status='Cancelled'
    ).exists()

    if existing_request:
        messages.warning(
            request,
            'You already have a request or booking for this class.'
        )
        return redirect('explore_classes')

    Reservation.objects.create(
        member=request.user,
        gym_class=gym_class,
        status='Pending'
    )

    messages.success(
        request,
        'Your class booking request has been sent to the admin!'
    )

    return redirect('my_reservations')


# API: LIST LOGGED-IN MEMBER'S RESERVATIONS
class MyReservationListAPI(generics.ListAPIView):

    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        return Reservation.objects.filter(
            member=self.request.user
        ).select_related(
            'member',
            'gym_class',
            'gym_class__trainer'
        ).order_by('-booking_date')
