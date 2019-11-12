from .models import Star, Journey
from .serializers import JourneySerializer, StarSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework import permissions
from journey.permissions import IsOwnerOrReadOnly
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser


class StarList(APIView):
    permissions = [IsOwnerOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, journey_id):
        stars = Star.objects.filter(journey_id=journey_id)
        serializer = StarSerializer(stars, many=True)
        return Response(serializer.data)

    def post(self, request):
        star_serializer = StarSerializer(data=request.data)
        if star_serializer.is_valid(raise_exception=True):
            star_serializer.save()
            return Response(StarSerializer.data, status=status.HTTP_201_CREATED)
        return Response(StarSerializer.errors, status=status.HTTP_400_BAD_REQUEST)


class JourneyList(APIView):
    permission_classes = [IsOwnerOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, user_id):
        journeys = Journey.objects.filter(user_id=user_id)
        serializer = JourneySerializer(journeys, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        print(request.content_type)
        serializer = JourneySerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.create(serializer.validated_data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

