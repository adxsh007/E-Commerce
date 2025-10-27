from rest_framework import generics, serializers
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.core.mail import send_mail
import random

from .models import User, OTP
from .serializers import SignupSerializer, OTPVerifySerializer, ChangePasswordSerializer

# ---------------- Signup ----------------
class SignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        # Generate OTP
        code = str(random.randint(100000, 999999))
        OTP.objects.create(user=user, code=code)

        # Send OTP via email
        send_mail(
            subject="Your Signup OTP",
            message=f"Hello {user.username}, your OTP is {code}",
            from_email=None,
            recipient_list=[user.email],
        )

        return Response({"message": "User created, OTP sent to email"})


# ---------------- OTP Verify (No tokens returned) ----------------
class OTPVerifyView(generics.GenericAPIView):
    serializer_class = OTPVerifySerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        phone = serializer.validated_data['phone']
        code = serializer.validated_data['code']

        try:
            otp = OTP.objects.filter(user__phone=phone, code=code, is_used=False).latest('created_at')
        except OTP.DoesNotExist:
            return Response({"error": "Invalid OTP"}, status=400)

        otp.is_used = True
        otp.save()

        user = otp.user
        user.is_verified = True
        user.save()

        return Response({"message": "OTP verified successfully"})


# ---------------- Login (Only here tokens are generated) ----------------
class CustomTokenObtainPairSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')   # now matches request body
        password = attrs.get('password')

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid credentials")

        if not user.is_verified:
            raise serializers.ValidationError("User not verified via OTP")

        if not user.check_password(password):
            raise serializers.ValidationError("Invalid credentials")

        refresh = RefreshToken.for_user(user)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }



class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


# ---------------- Forgot Password ----------------
class ForgotPasswordView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')  # Changed from phone to email
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        # Generate OTP
        code = str(random.randint(100000, 999999))
        OTP.objects.create(user=user, code=code)

        # Send OTP via email
        send_mail(
            subject="Your Password Reset OTP",
            message=f"Hello {user.username}, your OTP is {code}",
            from_email=None,
            recipient_list=[user.email],
        )

        return Response({"message": "OTP sent to your email for password reset"})



# ---------------- Reset Password ----------------
class ResetPasswordView(generics.GenericAPIView):
    def post(self, request):
        email = request.data.get('email')
        code = request.data.get('code')
        new_password = request.data.get('new_password')

        try:
            otp = OTP.objects.filter(user__email=email, code=code, is_used=False).latest('created_at')
        except OTP.DoesNotExist:
            return Response({"error": "Invalid OTP"}, status=400)

        otp.is_used = True
        otp.save()

        user = otp.user
        user.set_password(new_password)
        user.save()

        return Response({"message": "Password reset successful"})


# ---------------- Change Password ----------------
class ChangePasswordView(generics.UpdateAPIView):
    serializer_class = ChangePasswordSerializer

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        if not user.check_password(request.data.get("old_password")):
            return Response({"old_password": "Wrong password"}, status=400)
        user.set_password(request.data.get("new_password"))
        user.save()
        return Response({"status": "Password changed successfully"})
