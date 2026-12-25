
from django.contrib import admin, messages
from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'member',
        'gym_class',
        'booking_date',
        'status',
    )

    list_filter = (
        'status',
        'booking_date',
        'gym_class',
    )

    search_fields = (
        'member__username',
        'member__email',
        'gym_class__name',
    )

    ordering = ('-booking_date',)
    list_per_page = 20

    # Booking date cannot be changed, but status can be updated.
    readonly_fields = ('booking_date',)

    autocomplete_fields = (
        'member',
        'gym_class',
    )

    actions = (
        'approve_requests',
        'cancel_requests',
        'complete_bookings',
    )

    fieldsets = (
        ('Reservation Information', {
            'fields': (
                'member',
                'gym_class',
            )
        }),

        ('Booking Details', {
            'fields': (
                'booking_date',
                'status',
            )
        }),
    )

    @admin.action(description='Approve selected requests')
    def approve_requests(self, request, queryset):

        approved = 0
        rejected = 0

        for reservation in queryset.select_related('gym_class'):

            if reservation.status != 'Pending':
                continue

            gym_class = reservation.gym_class

            booked_count = Reservation.objects.filter(
                gym_class=gym_class,
                status='Booked'
            ).count()

            if booked_count >= gym_class.capacity:
                rejected += 1
                continue

            reservation.status = 'Booked'
            reservation.save(update_fields=['status'])
            approved += 1

        if approved:
            self.message_user(
                request,
                f'{approved} booking request(s) approved.',
                messages.SUCCESS
            )

        if rejected:
            self.message_user(
                request,
                f'{rejected} request(s) could not be approved because class capacity is full.',
                messages.WARNING
            )

    @admin.action(description='Cancel selected reservations')
    def cancel_requests(self, request, queryset):

        updated = queryset.exclude(
            status='Cancelled'
        ).update(status='Cancelled')

        self.message_user(
            request,
            f'{updated} reservation(s) cancelled.',
            messages.SUCCESS
        )

    @admin.action(description='Mark selected bookings as completed')
    def complete_bookings(self, request, queryset):

        updated = queryset.filter(
            status='Booked'
        ).update(status='Completed')

        self.message_user(
            request,
            f'{updated} booking(s) marked as completed.',
            messages.SUCCESS
        )
