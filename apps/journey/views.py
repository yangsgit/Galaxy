from .models import Star, Journey
from .serializers import JourneySerializer, StarSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework import permissions
from journey.permissions import IsOwnerOrReadOnly

class StarList(APIView):
    permissions = [IsOwnerOrReadOnly]

    def get(self, request, journey_id):
        stars = Star.objects.filter(journey_id=journey_id)
        serializer = StarSerializer(stars, many=True)
        return Response(serializer.data)

    def post(self, request):
        star_serializer = StarSerializer(data=request.data)
        if star_serializer.is_valid(raise_exception=True):
            star_serializer.save()
            return Response(starSerializer.data, status=status.HTTP_201_CREATED)
        return Response(starSerializer.errors, status=status.HTTP_400_BAD_REQUEST)


class JourneyList(APIView):
    permission_classes = [IsOwnerOrReadOnly, permissions.IsAuthenticatedOrReadOnly]

    def get(self, request):
        journey = Journey.objects.get(user_id=request.query_params['user_id'])
        serializer = JourneySerializer(journey, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = JourneySerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


