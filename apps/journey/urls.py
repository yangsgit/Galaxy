from django.urls import path
from journey import views

urlpatterns = [
    path('journeys/<int:user_id>', views.JourneyList.as_view()),
    path('stars/<int:journey_id>', views.StarList.as_view())
]