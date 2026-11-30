# USERS URLS
from django.urls import path, re_path, include
from . import views

urlpatterns = [
    path('register/<str:token>', views.registration, name='users_registration'),
    re_path(r'^login/$', views.registration, name='users_login'),
    re_path(r'^profile/', views.profile, name='users_profile'),
    re_path(r'^organization/', views.organization, name='users_organization'),
]