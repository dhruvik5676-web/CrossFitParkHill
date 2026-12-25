
from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'member',
        'attendance_date',
        'check_in',
        'check_out',
        'status',
    )

    list_filter = (
        'status',
        'attendance_date',
    )

    search_fields = (
        'member__username',
        'member__email',
    )

    ordering = ('-attendance_date',)

    list_per_page = 20

    list_editable = ('status',)

    readonly_fields = ('created_at',)

    date_hierarchy = 'attendance_date'

    fieldsets = (
        ('Member Information', {
            'fields': ('member',)
        }),

        ('Attendance Details', {
            'fields': (
                'attendance_date',
                'check_in',
                'check_out',
                'status',
            )
        }),

        ('System Information', {
            'fields': ('created_at',)
        }),
    )
