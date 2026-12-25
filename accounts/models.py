from django.db import models
from django.contrib.auth.models import User


class AdminAccount(User):

    class Meta:
        proxy = True
        verbose_name = "Admin Account"
        verbose_name_plural = "Admin Accounts"