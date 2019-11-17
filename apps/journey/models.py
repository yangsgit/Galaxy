from django.db import models
from users.models import UserProfile
import uuid


class Journey(models.Model):
    def user_directory_path(self, filename=None):
        filename = uuid.uuid4().hex
        return '{0}/{1}'.format(self.user.id, filename)

    user = models.ForeignKey(to=UserProfile, related_name="journeys", on_delete=models.CASCADE)
    category = models.CharField(null=False, max_length=50)
    cover = models.ImageField(upload_to=user_directory_path)
    created = models.CharField(null=True, max_length=50)
    name = models.CharField(null=False, max_length=50)


class Star(models.Model):
    journey = models.ForeignKey(to=Journey, related_name="stars", on_delete=models.CASCADE)
    latitude = models.FloatField(null=False)
    longitude = models.FloatField(null=False)
    created = models.CharField(null=False, max_length=50)


class StarPhoto(models.Model):
    def star_directory_path(self, filename=None):
        filename = uuid.uuid4().hex
        return '{0}/{1}'.format(self.star_id, filename)

    star = models.ForeignKey(to=Star, related_name="photos", on_delete=models.CASCADE)
    created = models.CharField(null=False, max_length=50)
    log = models.CharField(null=True, max_length=500)
    image = models.ImageField(upload_to=star_directory_path)


