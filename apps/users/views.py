from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from users.models import UserProfile, VerifyCode
from django.contrib.auth.backends import ModelBackend
from users.serializers import UserProfileSerializer
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from random import randint
from datetime import datetime
from utility.send_email import send_email

User = get_user_model()


class CustomBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            user = UserProfile.objects.get(Q(username=username) | Q(email=username))
            if user.check_password(password):
                return user
        except Exception as e:
            return e


class UserProfileView(APIView):
    def post(self, request, code):
        if not self.is_verify_code_valid(request.data['email'], code):
            return Response({"error": "code is not valid"}, status=status.HTTP_400_BAD_REQUEST)
        serializer = UserProfileSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.create(serializer.validated_data)
        user.set_password(serializer.validated_data['password'])
        user.is_active = True
        user.save()
        return Response(status=status.HTTP_201_CREATED)

    def is_verify_code_valid(self, email, code):
        verify_code = VerifyCode.objects.filter(email=email)
        if len(verify_code) != 1:
            return False
        time_interval = (verify_code[0].add_time - datetime.now()).seconds
        if time_interval > 180 or verify_code[0] != code:
            return False
        return True


class VerifyCodeView(APIView):
    """
    generate new verify code, send to user email
    """

    def get(self, request, recipient_email):
        code = randint(1000, 9999)
        vc, created = VerifyCode.objects.get_or_create(email=recipient_email)
        if vc:
            vc.code = code
            vc.save()
        print(vc, created)
        email_subject = """
Dear user:
        
Thank you for registering Chastar, please use the following code to verify:
{}

Best regards,
chastar Developer"""

        send_email('Registration Code', email_subject.format(code), [recipient_email])
        return Response(code, status=status.HTTP_200_OK)
