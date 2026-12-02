# USERS URLS
from django.urls import path, re_path, include
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('register/<str:token>', views.registration, name='users_registration'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='users_logout'),
    path('login', auth_views.LoginView.as_view(template_name='users/login.html'), name='users_login'),
    path('profile/<int:user_id>', views.profile, name='users_profile'),
    path('organization/<int:org_id>', views.organization, name='users_organization'),
    path('organization/<int:org_id>/invites', views.organization_invites, name='users_organization_invites'),
]