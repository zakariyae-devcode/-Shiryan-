from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser,BaseUserManager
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
    

    class Role(models.TextChoices):
        USER = "user", "مستخدم"
        ADMIN = "admin", "مشرف"


    class Status(models.TextChoices):
        ACTIVE  = "active" , "مفعل"
        PENDING = "pending", "قيد المرجعة"
        BANNED  = "banned" , "محظور"


    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, verbose_name="email")
    role = models.CharField(
        max_length=10, choices=Role.choices, default=Role.USER, verbose_name="roles"
    )
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.ACTIVE, verbose_name="الحالة"
    )

    def save(self,*args,**kwargs):
        self.is_active = self.status != self.Status.BANNED
        super().save(*args,**kwargs)

    def __str__(self):
        return self.username