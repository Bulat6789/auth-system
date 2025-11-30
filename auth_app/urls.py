from django.urls import path
from .views import (
    RegisterView, LoginView, LogoutView, ProfileView, DeleteAccountView,
    ProjectListView, DocumentListView,
    ResourceAdminView, PermissionAdminView, RoleAdminView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/delete/', DeleteAccountView.as_view(), name='delete-account'),
    path('projects/', ProjectListView.as_view(), name='projects'),
    path('documents/', DocumentListView.as_view(), name='documents'),
    path('admin/resources/', ResourceAdminView.as_view(), name='admin-resources'),
    path('admin/permissions/', PermissionAdminView.as_view(), name='admin-permissions'),
    path('admin/roles/', RoleAdminView.as_view(), name='admin-roles'),
]