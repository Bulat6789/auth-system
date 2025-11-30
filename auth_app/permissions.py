from rest_framework.permissions import BasePermission
from .models import Permission, UserRole, RolePermission
import jwt
from django.conf import settings
from .models import User

class JWTAuthentication:
    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        
        if not auth_header.startswith('Bearer '):
            return None
        
        token = auth_header.split(' ')[1]
        
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
            user_id = payload.get('user_id')
            user = User.objects.get(id=user_id, is_active=True)
            return (user, token)
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, User.DoesNotExist):
            return None

class IsAuthenticated(BasePermission):
    def has_permission(self, request, view):
        auth = JWTAuthentication()
        user_token = auth.authenticate(request)
        
        if user_token:
            request.user, request.auth = user_token
            return True
        return False

class HasPermission(BasePermission):
    def __init__(self, resource_type, action):
        self.resource_type = resource_type
        self.action = action
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        user_has_permission = Permission.objects.filter(
            user=request.user,
            resource__resource_type=self.resource_type,
            action=self.action
        ).exists()
        
        if user_has_permission:
            return True
        
        user_roles = UserRole.objects.filter(user=request.user).values_list('role_id', flat=True)
        role_has_permission = RolePermission.objects.filter(
            role_id__in=user_roles,
            resource__resource_type=self.resource_type,
            action=self.action
        ).exists()
        
        return role_has_permission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_superuser