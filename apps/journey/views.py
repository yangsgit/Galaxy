from .models import Star, Journey
from .serializers import JourneySerializer, StarSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework import permissions

class StarList(APIView):
    def get(self, request, journey_id):
        stars = Star.objects.filter(journey_id=journey_id)
        serializer = StarSerializer(stars, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        # journey = Journey.objects.all(pk=journey_id)
        star_serializer = StarSerializer(data=request.data)
        if star_serializer.is_valid():
            star_serializer.save()
            return Response(starSerializer.data, status=status.HTTP_201_CREATED)
        return Response(starSerializer.errors, status=status.HTTP_400_BAD_REQUEST)


class JourneyList(APIView):
    # permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    def get(self, request, format=None):
        journey = Journey.objects.filter(user=self.request.user.id)
        serializer = JourneySerializer(journey, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = JourneySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


