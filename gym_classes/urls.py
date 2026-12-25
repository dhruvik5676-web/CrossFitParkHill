from django.urls import path
from . import views

urlpatterns = [
    # Website
    path(
        '',
        views.explore_classes,
        name='explore_classes'
    ),

    # REST API
    path(
        'api/',
        views.GymClassListAPI.as_view(),
        name='api_gym_classes'
    ),
]