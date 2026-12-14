from django.contrib.auth import authenticate, get_user_model
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

User = get_user_model()


def _user_payload(user):
    return {
        "id": user.pk,
        "username": user.username,
        "email": user.email,
        "full_name": user.get_full_name() or user.username,
        "role": "admin" if user.is_staff else "user",
        "is_staff": user.is_staff,
        "is_superuser": user.is_superuser,
    }


def _find_user(identifier):
    """Login uchun username, email yoki telefon formatidagi qiymatni topadi."""
    identifier = (identifier or "").strip()
    if not identifier:
        return None

    user = User.objects.filter(username__iexact=identifier).first()
    if user:
        return user

    if "@" in identifier:
        return User.objects.filter(email__iexact=identifier).first()

    # Telefon raqam kiritilganda bo'shliq, chiziqcha va + belgisini olib tashlaymiz
    digits = "".join(ch for ch in identifier if ch.isdigit())
    if digits:
        for candidate in User.objects.exclude(email=""):
            candidate_digits = "".join(ch for ch in candidate.email if ch.isdigit())
            if candidate_digits and candidate_digits.endswith(digits[-9:]):
                return candidate
    return None


@api_view(["POST"])
@authentication_classes([])
@permission_classes([AllowAny])
def login(request):
    """Admin panelga kirish: username/email + parol -> token."""
    identifier = request.data.get("username") or request.data.get("login") or request.data.get("phone") or ""
    password = request.data.get("password") or ""

    if not identifier or not password:
        return Response(
            {"detail": "Login va parolni kiriting."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = _find_user(identifier)
    if user is None:
        return Response(
            {"detail": "Login yoki parol noto'g'ri."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(request, username=user.username, password=password)
    if user is None or not user.is_active:
        return Response(
            {"detail": "Login yoki parol noto'g'ri."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if not user.is_staff:
        return Response(
            {"detail": "Bu hisob administrator huquqiga ega emas."},
            status=status.HTTP_403_FORBIDDEN,
        )

    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key, "user": _user_payload(user)})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def me(request):
    return Response(_user_payload(request.user))


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout(request):
    Token.objects.filter(user=request.user).delete()
    return Response({"detail": "Tizimdan chiqdingiz."})
