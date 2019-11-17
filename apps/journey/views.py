from .models import Star, Journey, StarPhoto
from .serializers import JourneySerializer, StarSerializer, StarPhotoSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser


class JourneyList(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, user_id):
        journeys = Journey.objects.filter(user_id=user_id)
        serializer = JourneySerializer(journeys, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = JourneySerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.create(serializer.validated_data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StarList(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, journey_id):
        stars = Star.objects.filter(journey_id=journey_id)
        serializer = StarSerializer(stars, many=True)
        return Response(serializer.data)

    def post(self, request, **kwargs):
        star_serializer = StarSerializer(data=request.data)
        self.check_object_permissions(request, star_serializer)
        if star_serializer.is_valid(raise_exception=True):
            star_serializer.save()
            return Response(star_serializer.data, status=status.HTTP_201_CREATED)
        return Response(StarSerializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StarPhotoList(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request, star_id):
        photos = StarPhoto.objects.filter(star_id=star_id)
        serializer = StarPhotoSerializer(photos, many=True)
        return Response(serializer.data)

    def post(self, request, **kwargs):
        photo_serializer = StarPhotoSerializer(data=request.data)
        if photo_serializer.is_valid(raise_exception=True):
            photo_serializer.save()
            return Response(photo_serializer.data, status=status.HTTP_201_CREATED)
        return Response(StarPhotoSerializer.errors, status=status.HTTP_400_BAD_REQUEST)
