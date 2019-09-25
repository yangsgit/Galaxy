from rest_framework import serializers
from journey.models import Journey, Star, StarPhoto


class JourneySerializer(serializers.ModelSerializer):
    class Meta:
        model = Journey
        fields = "__all__"


class StarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Star
        fields = "__all__"


class StarPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarPhoto
        fields = "__all__"

