from datetime import datetime

from django.db import models
from django.contrib.auth.models import AbstractUser


class UserProfile(AbstractUser):
    name = models.CharField(max_length=30, null=True)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(max_length=100, null=False)
    password = models.CharField(max_length=20, null=False)
    def __str__(self):
        return self.name


class UserSubscribe(models.Model):
    user = models.ForeignKey(UserProfile, related_name='current_user', on_delete=models.CASCADE)
    subscribe = models.ForeignKey(UserProfile, related_name='subscribe', on_delete=models.CASCADE)


class VerifyCode(models.Model):
    code = models.CharField(max_length=10)
    email = models.EmailField()
    add_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code