
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from rest_framework import generics, permissions

from .models import GymClass
from .serializers import GymClassSerializer


# WEBSITE: EXPLORE ACTIVE CLASSES
@login_required
def explore_classes(request):

    classes = GymClass.objects.filter(
        is_active=True
    ).order_by('schedule')

    context = {
        'classes': classes,
    }

    return render(
        request,
        'gym_classes/explore_classes.html',
        context
    )


# API: LIST ACTIVE GYM CLASSES
class GymClassListAPI(generics.ListAPIView):

    queryset = GymClass.objects.filter(
        is_active=True
    ).select_related('trainer').order_by('schedule')

    serializer_class = GymClassSerializer
    permission_classes = [permissions.AllowAny]
