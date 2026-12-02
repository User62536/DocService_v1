# DOCUMENTS URLS
from django.urls import path, re_path, include
from . import views

urlpatterns = [
    re_path(r'^search', views.search, name='documents_search'),
    path('view/<int:document_id>', views.view, name='documents_view'),
    path('upload/', views.upload, name='documents_upload')
]