
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.db.models import Q

from .models import AdminAccount


# Remove Django's default User registration
admin.site.unregister(User)


# NORMAL MEMBER ACCOUNTS
@admin.register(User)
class MemberUserAdmin(UserAdmin):

    list_display = (
        'id',
        'username',
        'email',
        'first_name',
        'last_name',
        'is_active',
    )

    list_filter = ('is_active',)

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )

    ordering = ('username',)

    list_per_page = 20

    # Do not expose administrator permissions to member management.
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Important dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    readonly_fields = ('last_login', 'date_joined')

    def get_queryset(self, request):
        return super().get_queryset(request).filter(
            is_staff=False,
            is_superuser=False
        )

    def save_model(self, request, obj, form, change):
        obj.is_staff = False
        obj.is_superuser = False
        super().save_model(request, obj, form, change)


# ADMIN ACCOUNTS
@admin.register(AdminAccount)
class AdminAccountAdmin(UserAdmin):

    list_display = (
        'id',
        'username',
        'email',
        'first_name',
        'last_name',
        'is_staff',
        'is_superuser',
        'is_active',
    )

    list_filter = (
        'is_active',
        'is_superuser',
        'is_staff',
    )

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )

    ordering = ('username',)

    list_per_page = 20

    readonly_fields = (
        'last_login',
        'date_joined',
    )

    def get_queryset(self, request):
        return super().get_queryset(request).filter(
            Q(is_staff=True) | Q(is_superuser=True)
        )

    def save_model(self, request, obj, form, change):
        obj.is_staff = True
        obj.is_superuser = True
        super().save_model(request, obj, form, change)
