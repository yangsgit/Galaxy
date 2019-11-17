from rest_framework import serializers
from journey.models import Journey, Star, StarPhoto
from users.models import UserProfile


class JourneySerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=UserProfile.objects.all())
    cover = serializers.ImageField(use_url=True)

    class Meta:
        model = Journey
        fields = '__all__'


class StarSerializer(serializers.ModelSerializer):
    journey = serializers.PrimaryKeyRelatedField(queryset=Journey.objects.all())

    class Meta:
        model = Star
        fields = "__all__"


class StarPhotoSerializer(serializers.ModelSerializer):
    star = serializers.PrimaryKeyRelatedField(queryset=Star.objects.all())
    image = serializers.ImageField(use_url=True)

    class Meta:
        model = StarPhoto
        fields = "__all__"

