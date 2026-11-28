# DOCUMENTS URLS
from django.urls import path, re_path, include
from . import views

urlpatterns = [
    re_path(r'^search', views.search, name='documents_search'),
    re_path(r'^view/(?P<document_id>\d+)$', views.view, name='documents_view'),
    re_path(r'^upload', views.upload, name='documents_upload')
]