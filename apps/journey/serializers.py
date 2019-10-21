from rest_framework import serializers
from journey.models import Journey, Star, StarPhoto
from users.serializers import UserProfileSerializer


class JourneySerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Journey
        fields = ['user_id', 'category', 'cover', 'name']


class StarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Star
        fields = "__all__"


class StarPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarPhoto
        fields = "__all__"

