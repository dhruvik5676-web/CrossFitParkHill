
from django.urls import path
from . import views

urlpatterns = [

    # WEBSITE URL
    path(
        '',
        views.find_trainers,
        name='find_trainers'
    ),

    # REST API URL
    path(
        'api/',
        views.TrainerListAPI.as_view(),
        name='api_trainers'
    ),
]
