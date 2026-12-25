
from django.contrib import admin
from .models import MembershipPlan, Membership


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'price',
        'duration_days',
        'is_active',
        'created_at',
    )

    list_filter = (
        'is_active',
        'name',
    )

    search_fields = (
        'name',
        'description',
    )

    ordering = ('price',)

    list_per_page = 20

    list_editable = ('is_active',)

    readonly_fields = ('created_at',)


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'show_username',
        'plan',
        'start_date',
        'end_date',
        'status',
    )

    list_filter = (
        'status',
        'plan',
        'start_date',
        'end_date',
    )

    search_fields = (
        'member__username',
        'member__email',
        'plan__name',
    )

    ordering = ('-start_date',)

    list_per_page = 20

    list_editable = ('status',)

    autocomplete_fields = ('member', 'plan')

    @admin.display(description='Username', ordering='member__username')
    def show_username(self, obj):
        return obj.member.username
