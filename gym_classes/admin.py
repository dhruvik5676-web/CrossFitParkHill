
from django.contrib import admin
from .models import GymClass


@admin.register(GymClass)
class GymClassAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'trainer',
        'level',
        'schedule',
        'repeat_weekly',
        'is_active',
    )

    list_filter = (
        'level',
        'is_active',
        'repeat_weekly',
        'schedule',
        'trainer',
    )

    search_fields = (
        'name',
        'trainer__name',
        'trainer_name',
        'description',
    )

    ordering = ('-created_at',)

    list_per_page = 20

    readonly_fields = (
        'created_at',
        'generated_from',
    )

    list_editable = (
        'is_active',
    )

    fieldsets = (
        ('Class Information', {
            'fields': (
                'name',
                'description',
                'trainer',
                'trainer_name',
            )
        }),

        ('Class Details', {
            'fields': (
                'level',
                'duration_minutes',
                'capacity',
                'schedule',
                'is_active',
            )
        }),

        ('Weekly Recurrence Settings', {
            'fields': (
                'repeat_weekly',
                'repeat_until',
            ),
            'description': 'Enable this option to generate a new session every week.'
        }),

        ('System Information', {
            'fields': (
                'generated_from',
                'created_at',
            )
        }),
    )
