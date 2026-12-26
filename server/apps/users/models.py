from django.db import models
import uuid
from django.core.validators import RegexValidator
from django.contrib.auth.models import AbstractUser,BaseUserManager

class Region(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, unique=True, verbose_name="اسم الجهة")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "جهة"
        verbose_name_plural = "الجهات"

    def __str__(self):
        return self.name

class City(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, verbose_name="اسم المدينة")
    address=models.TextField(blank=True,default="اسم العنوان")

    region = models.ForeignKey(
        Region, on_delete=models.PROTECT, related_name="cities", verbose_name="الجهة"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "مدينة"
        verbose_name_plural = "المدن"

    def __str__(self):
        return self.name
#-----------------------------------------------#


class CustomUserManager(BaseUserManager):
    """
    مدير مخصص لنموذج المستخدم للتحكم في كيفية إنشاء المستخدم العادي والمشرف (Superuser).
    """
    def create_user(self, username, email=None, password=None, **extra_fields):
        if not username:
            raise ValueError('اسم المستخدم (username) إلزامي.')
        
        if email:
            email = self.normalize_email(email)
            
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)  # لتشفير كلمة المرور بأمان
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('يجب أن يحتوي المشرف (Superuser) على is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('يجب أن يحتوي المشرف (Superuser) على is_superuser=True.')

        return self.create_user(username, email, password, **extra_fields)

class User(AbstractUser):
    cin_validator = RegexValidator(regex=r'^[A-Z]{1,2}[0-9]{5,6}$',message='رقم بطاقة التعريف الوطنية غير صالح. يجب أن يبدأ بحرف أو حرفين كبيرين يليهما 5 إلى 6 أرقام.')

    class Role(models.TextChoices):
        USER = "user", "مستخدم"
        ADMIN = "admin", "مشرف"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cin = models.CharField(max_length=10, validators=[cin_validator],unique=True,null=True,blank=True)
    phone = models.CharField(max_length=20, blank=True)
    city = models.ForeignKey(City, on_delete=models.PROTECT, null=True, blank=True)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.USER)