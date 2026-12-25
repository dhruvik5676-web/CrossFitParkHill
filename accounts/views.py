
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils import timezone

from memberships.models import Membership
from gym_classes.models import GymClass
from reservations.models import Reservation
from attendance.models import Attendance


# MEMBER REGISTRATION
def register(request):

    if request.user.is_authenticated and not request.user.is_superuser:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Member account created successfully!'
            )
            return redirect('register')

    else:
        form = UserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# MEMBER LOGIN
def member_login(request):

    if request.user.is_authenticated:

        if request.user.is_superuser or request.user.is_staff:
            return redirect('/admin/')

        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_superuser or user.is_staff:
                messages.error(
                    request,
                    'Admin accounts cannot use Member Login.'
                )
                return redirect('login')

            login(request, user)

            messages.success(
                request,
                'Member login successful!'
            )

            return redirect('dashboard')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'accounts/login.html')


# MEMBER DASHBOARD
@login_required
def dashboard(request):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    today = timezone.now().date()

    # 1. MEMBERSHIP COUNT
    active_memberships = Membership.objects.filter(
        member=request.user,
        status='Active',
        end_date__gte=today
    ).count()

    current_membership = Membership.objects.filter(
        member=request.user,
        status='Active',
        end_date__gte=today
    ).select_related('plan').first()

    # 2. AVAILABLE CLASSES COUNT
    total_classes = GymClass.objects.filter(
        is_active=True
    ).count()

    # 3. MEMBER BOOKINGS COUNT
    total_bookings = Reservation.objects.filter(
        member=request.user
    ).exclude(
        status='Cancelled'
    ).count()

    # 4. MEMBER FITNESS / ATTENDANCE COUNT
    total_attendance = Attendance.objects.filter(
        member=request.user,
        status='Present'
    ).count()

    context = {
        'active_memberships': active_memberships,
        'current_membership': current_membership,
        'total_classes': total_classes,
        'total_bookings': total_bookings,
        'total_attendance': total_attendance,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )


# MEMBER LOGOUT
@login_required
def member_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('home')

# MEMBER PROFILE
@login_required
def my_profile(request):

    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')

    return render(
        request,
        'accounts/my_profile.html',
        {'profile': request.user}
    )

