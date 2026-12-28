from axes.signals import user_locked_out
from django.dispatch import receiver
from rest_framework.exceptions import PermissionDenied
from django.conf import settings
from django.core.mail import send_mail
from django_rest_passwordreset.signals import reset_password_token_created

@receiver(user_locked_out)
def on_locked_out(*args, **kwargs):
    return PermissionDenied("لقد تجاوزت الحد المسموح به الرجاء الانتظار خمس دقائق ثم أعد المحاولة")

@receiver(reset_password_token_created)
def send_reset_email(sender, instance, reset_password_token,*args, **kwargs):
    link = f"{settings.FRONTEND_URL}/reset-password?token={reset_password_token.key}"
    send_mail("Password Reset", link, None, [reset_password_token.user.email])