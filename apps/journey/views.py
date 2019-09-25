from django.shortcuts import render
from rest_framework import mixins
from rest_framework.pagination import PageNumberPagination
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import Star, StarPhoto, Journey
from .serializers import JourneySerializer, StarSerializer
from rest_framework import generics


class StarListViewSet(generics.ListCreateAPIView):
    queryset = Star.objects.all()
    serializer_class = StarSerializer


class JourneyViewSet(generics.ListCreateAPIView, generics.RetrieveDestroyAPIView):
    queryset = Journey.objects.all()
    serializer_class = JourneySerializer
