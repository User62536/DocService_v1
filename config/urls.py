from django.contrib import admin
from django.urls import path, re_path, include
from django.conf.urls.static import static
#from django.shortcuts import render

import views

from errors import renderError

urlpatterns = [
	path('admin/', admin.site.urls),
	path('', views.home, name='home'),

	path('sign-up/<str:code>', views.signUp, name='sign-up'),
	path('sign-in/', views.signIn, name='sign-in'),
	path('sign-out/', views.signOut, name='sign-out'),

	path('profile/<int:userID>', views.profileView, name='profileView'),
	path('org/<int:orgID>', views.orgView, name='orgView'),
	path('org/<int:orgID>/invites', views.orgInvites, name='orgInvites'),

	path('search/', views.search, name='search'),
	
	path('upload/', views.upload, name='upload'),
	path('document/<int:docID>', views.docView, name='documentView'),
	path('document/<int:docID>/edit', views.docEdit, name='documentEdit'),
	path('download/<int:fileID>', views.download, name='download'),

]

from django.conf import settings
if settings.DEBUG:
	urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
