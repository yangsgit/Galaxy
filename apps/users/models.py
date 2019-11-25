from datetime import datetime

from django.db import models
from django.contrib.auth.models import AbstractUser
from utility.file_path import upload_file_path


class UserProfile(AbstractUser):
    def user_portrait_path(self, filename=None):
        return upload_file_path(self.id)

    name = models.CharField(max_length=30, null=True, unique=True)
    mobile = models.CharField(max_length=15, null=True)
    portrait = models.ImageField(upload_to=user_portrait_path, null=True)

    def __str__(self):
        return self.username


class UserSubscribe(models.Model):
    following = models.ForeignKey(UserProfile, related_name='following', on_delete=models.CASCADE)
    follower = models.ForeignKey(UserProfile, related_name='follower', on_delete=models.CASCADE)


class VerifyCode(models.Model):
    user = models.ForeignKey(to=UserProfile, on_delete=models.CASCADE)
    code = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    add_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.code
