from rest_framework.permissions import BasePermission
from .models import User


class CanBlockAccount(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and (user.role ==  user.is_superuser)

    def has_object_permission(self, request, view, obj):
        if obj == request.user or obj.is_superuser:
            return False
        if obj.role == User.Role.ADMIN:
            return request.user.is_superuser
        return True

class IsAdminRole(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and user.role == User.Role.ADMIN


class IsUserRole(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and user.role == User.Role.USER