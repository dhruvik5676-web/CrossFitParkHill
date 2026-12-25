
from django.contrib import admin
from django.urls import path, include

from gym_admin import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('custom-admin/', views.admin_dashboard, name='admin_dashboard'),

    path('', include('core.urls')),

    path('accounts/', include('accounts.urls')),

    path('memberships/', include('memberships.urls')),

    path('classes/', include('gym_classes.urls')),

    path('reservations/', include('reservations.urls')),

    path('attendance/', include('attendance.urls')),

    path('trainers/', include('trainers.urls')),
]
