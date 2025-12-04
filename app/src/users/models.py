from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin
from django.db import models

from school.mixins import UUIDPrimaryKeyMixin
from users.managers import CustomUserManager


class User(UUIDPrimaryKeyMixin, AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=255, unique=True)

    USERNAME_FIELD = "username"

    objects = CustomUserManager()

    @property
    def is_staff(self):
        return self.is_superuser
