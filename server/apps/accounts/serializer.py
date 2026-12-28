from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User

class RegisterAccountSerializer(ModelSerializer):

    class Meta:
        model=User
        fields=["username","email","first_name","last_name","password"]

        extra_kwargs={
            "username":{"required":True,"allow_blank":False},
            "email":{"required":True,"allow_blank":False},
            "first_name":{"required":False,"allow_blank":True},
            "last_name":{"required":False,'allow_blank':True},
            "password":{"required":True,'allow_blank':False,"min_length":8}

        }
    def create(self, validated_data):
        user=User.objects.create(**validated_data)
        return user


class UpdateAccountSerializer(ModelSerializer):

    class Meta:
        model=User
        fields=["username","email","first_name", "last_name"]

    def update(self, instance, validated_data):
        for attr , value in validated_data.items():
           setattr(instance,attr,value)
        instance.save()

        return instance
    
class AccountSerializer(ModelSerializer):
    class Meta:
        model=User
        fields=["username","email","first_name","last_name","role","status"]

           
class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True)
    confirm_password = serializers.CharField(required=True, write_only=True)


    def validate(self, attrs):
        if attrs['new_password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"password": "كلمات المرور الجديدة غير متطابقة."})
        return attrs

    def update(self, instance, validated_data):
        instance.set_password(validated_data['new_password'])
        instance.save()
        return instance


class LogoutSerializer(ModelSerializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        self.token = attrs['refresh']
        return attrs

    def save(self, **kwargs):
        try:
            RefreshToken(self.token).blacklist()
        except Exception as e:
            raise serializers.ValidationError({"detail": "التوكن غير صالح أو منتهي الصلاحية."})
        return self.token


class BlockAccountSerializer(ModelSerializer):
    
    class Meta:
        model=User
        fields=["status"]
        read_only_fields = ["status"]

    def update(self,instance,validated_data):
        instance.status=User.Status.BANNED
        instance.save()
        return instance



   







