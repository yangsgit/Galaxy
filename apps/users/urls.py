from django.urls import path
from users.views import UserProfileView

urlpatterns = [
    path('register/', UserProfileView.as_view()),
]