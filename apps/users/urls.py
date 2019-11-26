from django.urls import path
from users.views import UserProfileView, VerifyCodeView

urlpatterns = [
    path('register/', UserProfileView.as_view()),
    path('verify_code/<str:recipient_email>/', VerifyCodeView.as_view()),
]