from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from .models import User, Resource, Permission, Role, RolePermission, UserRole
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, UserProfileSerializer,
    ResourceSerializer, PermissionSerializer, RoleSerializer,
    RolePermissionSerializer, UserRoleSerializer
)
from .permissions import IsAuthenticated, HasPermission, IsAdmin
import jwt
from django.conf import settings

class RegisterView(APIView):
    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'message': 'Пользователь успешно зарегистрирован',
                'user_id': str(user.id)
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            
            try:
                user = User.objects.get(email=email, is_active=True)
                if user.check_password(password):
                    user.last_login = timezone.now()
                    user.save()
                    
                    token = user.generate_jwt_token()
                    return Response({
                        'token': token,
                        'user_id': str(user.id),
                        'email': user.email
                    })
                else:
                    return Response(
                        {'error': 'Неверный пароль'}, 
                        status=status.HTTP_401_UNAUTHORIZED
                    )
            except User.DoesNotExist:
                return Response(
                    {'error': 'Пользователь не найден'}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        return Response({'message': 'Успешный выход из системы'})

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response(serializer.data)
    
    def patch(self, request):
        serializer = UserProfileSerializer(
            request.user, 
            data=request.data, 
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteAccountView(APIView):
    permission_classes = [IsAuthenticated]
    
    def delete(self, request):
        user = request.user
        user.is_active = False
        user.save()
        return Response({'message': 'Аккаунт успешно удален'})

class ProjectListView(APIView):
    permission_classes = [IsAuthenticated, HasPermission('project', 'read')]
    
    def get(self, request):
        projects = [
            {'id': 1, 'name': 'Проект А', 'status': 'active'},
            {'id': 2, 'name': 'Проект Б', 'status': 'completed'},
            {'id': 3, 'name': 'Проект В', 'status': 'planning'},
        ]
        return Response(projects)

class DocumentListView(APIView):
    permission_classes = [IsAuthenticated, HasPermission('document', 'read')]
    
    def get(self, request):
        documents = [
            {'id': 1, 'title': 'Техническое задание', 'type': 'specification'},
            {'id': 2, 'title': 'Отчет по анализу', 'type': 'report'},
        ]
        return Response(documents)

class ResourceAdminView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        resources = Resource.objects.all()
        serializer = ResourceSerializer(resources, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ResourceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PermissionAdminView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        permissions = Permission.objects.all()
        serializer = PermissionSerializer(permissions, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = PermissionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RoleAdminView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        roles = Role.objects.all()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)