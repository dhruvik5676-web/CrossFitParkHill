
from django.contrib import admin
from .models import Trainer


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'phone',
        'specialization',
        'experience',
        'is_active',
    )

    list_filter = (
        'is_active',
        'specialization',
    )

    search_fields = (
        'name',
        'email',
        'phone',
        'specialization',
    )

    ordering = ('name',)

    list_per_page = 20
