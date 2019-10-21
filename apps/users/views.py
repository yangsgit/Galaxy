from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from users.models import UserProfile
from django.contrib.auth.backends import ModelBackend
from users.serializers import UserProfileSerializer
from rest_framework_jwt.serializers import jwt_encode_handler, jwt_payload_handler
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q

User = get_user_model()

#
# class CustomBackend(ModelBackend):
#     def authenticate(self, request, username=None, password=None, **kwargs):
#         try:
#             user = UserProfile.objects.get(username=username)
#             if user.check_password(password):
#                 return user
#         except Exception as e:
#             return e


class UserProfileView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = UserProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.create(serializer.validated_data)
        user.set_password(serializer.validated_data['password'])
        user.is_active = True
        user.save()
        return Response(status=status.HTTP_201_CREATED)
