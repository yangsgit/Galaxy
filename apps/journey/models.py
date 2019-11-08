from django.db import models
from users.models import UserProfile


class Journey(models.Model):
    def user_directory_path(self, filename):
        return 'media/{0}/{1}'.format(self.user.id, filename)

    user = models.ForeignKey(to=UserProfile, related_name="journeys", on_delete=models.CASCADE)
    category = models.CharField(null=False, max_length=50)
    cover = models.ImageField(upload_to=user_directory_path)
    created = models.DateTimeField(auto_now_add=True)
    name = models.CharField(null=False, max_length=50)


class Star(models.Model):
    journey = models.ForeignKey(to=Journey, related_name="stars", on_delete=models.CASCADE)
    latitude = models.FloatField(null=False)
    longitude = models.FloatField(null=False)
    createdTime = models.DateTimeField(auto_now_add=True)


class StarPhoto(models.Model):
    star = models.ForeignKey(to=Star, related_name="photos", on_delete=models.CASCADE)
    created = models.FloatField()
    image = models.ImageField(upload_to="star_photo")


