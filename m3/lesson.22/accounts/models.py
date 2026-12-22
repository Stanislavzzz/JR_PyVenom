from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    # telegram_id = models.PositiveBigIntegerField(null=True, blank=True, unique=True)
    pass