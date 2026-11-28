# USERS URLS
from django.urls import path, re_path, include
from . import views

urlpatterns = [
    re_path(r'^auth/', views.auth, name='users_auth'),
    re_path(r'^profile/', views.profile, name='users_profile'),
    re_path(r'^organization/', views.organization, name='users_organization'),
]