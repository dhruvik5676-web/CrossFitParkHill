
from datetime import date

from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from django.db.models import Count
from django.db.models.functions import TruncMonth

from django.contrib.auth.models import User
from memberships.models import Membership
from gym_classes.models import GymClass
from reservations.models import Reservation
from attendance.models import Attendance


@staff_member_required
def admin_dashboard(request):

    # MONTHLY MEMBERSHIP GROWTH - LAST 6 MONTHS

    today = date.today()

    monthly_memberships = (
        Membership.objects
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(total=Count('id'))
        .order_by('month')
    )

    monthly_data = {
        item['month'].strftime('%Y-%m'): item['total']
        for item in monthly_memberships
        if item['month'] is not None
    }

    month_labels = []
    membership_counts = []

    for i in range(5, -1, -1):

        month_number = today.month - i
        year = today.year

        while month_number <= 0:
            month_number += 12
            year -= 1

        month_date = date(year, month_number, 1)
        month_key = month_date.strftime('%Y-%m')

        month_labels.append(month_date.strftime('%b %Y'))
        membership_counts.append(monthly_data.get(month_key, 0))

    context = {

        # MEMBER STATISTICS
        'total_members': User.objects.filter(
            is_staff=False,
            is_superuser=False
        ).count(),

        # MEMBERSHIP STATISTICS
        'active_memberships': Membership.objects.filter(
            status='Active'
        ).count(),

        'expired_memberships': Membership.objects.filter(
            status='Expired'
        ).count(),

        'cancelled_memberships': Membership.objects.filter(
            status='Cancelled'
        ).count(),

        # GYM CLASS STATISTICS
        'total_classes': GymClass.objects.filter(
            is_active=True
        ).count(),

        # RESERVATION STATISTICS
        'total_reservations': Reservation.objects.count(),

        'booked_reservations': Reservation.objects.filter(
            status='Booked'
        ).count(),

        'completed_reservations': Reservation.objects.filter(
            status='Completed'
        ).count(),

        'cancelled_reservations': Reservation.objects.filter(
            status='Cancelled'
        ).count(),

        # ATTENDANCE STATISTICS
        'present_attendance': Attendance.objects.filter(
            status='Present'
        ).count(),

        'absent_attendance': Attendance.objects.filter(
            status='Absent'
        ).count(),

        # MONTHLY MEMBERSHIP GROWTH
        'month_labels': month_labels,
        'membership_counts': membership_counts,

        # RECENT RESERVATIONS
        'recent_reservations': Reservation.objects.select_related(
            'member',
            'gym_class'
        ).order_by('-booking_date')[:5],
    }

    return render(
        request,
        'gym_admin/dashboard.html',
        context
    )
