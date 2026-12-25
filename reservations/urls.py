
from django.urls import path
from . import views

urlpatterns = [

    # WEBSITE: MEMBER RESERVATIONS
    path(
        '',
        views.my_reservations,
        name='my_reservations'
    ),

    # WEBSITE: REQUEST CLASS BOOKING
    path(
        'request/<int:class_id>/',
        views.request_booking,
        name='request_booking'
    ),

    # REST API: MEMBER RESERVATIONS
    path(
        'api/my-reservations/',
        views.MyReservationListAPI.as_view(),
        name='api_my_reservations'
    ),
]
