
from django.urls import path
from . import views

urlpatterns = [

    # WEBSITE URLS
    path(
        '',
        views.membership_list,
        name='membership_list'
    ),

    path(
        'subscribe/<int:plan_id>/',
        views.subscribe_membership,
        name='subscribe_membership'
    ),

    path(
        'my-membership/',
        views.my_membership,
        name='my_membership'
    ),

    # REST API URLS
    path(
        'api/plans/',
        views.MembershipPlanListAPI.as_view(),
        name='api_membership_plans'
    ),

    path(
        'api/my-memberships/',
        views.MyMembershipListAPI.as_view(),
        name='api_my_memberships'
    ),
]
