
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from rest_framework import generics, permissions

from .models import Trainer
from .serializers import TrainerSerializer


# WEBSITE: FIND ACTIVE TRAINERS
@login_required
def find_trainers(request):

    trainers = Trainer.objects.filter(
        is_active=True
    ).order_by('name')

    context = {
        'trainers': trainers,
    }

    return render(
        request,
        'trainers/find_trainers.html',
        context
    )


# API: LIST ACTIVE TRAINERS
class TrainerListAPI(generics.ListAPIView):

    queryset = Trainer.objects.filter(
        is_active=True
    ).order_by('name')

    serializer_class = TrainerSerializer
    permission_classes = [permissions.AllowAny]
