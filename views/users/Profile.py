from django.contrib.auth.models import User
from models.users.Profile import Profile
from models.users.Organization import Organization
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from errors import renderError

@login_required
def profileView (request, userID=None):
	if userID != None:
		try:
			profile = Profile.objects.get(pk=userID)
		except Exception:
			return renderError(request, 'Unknown')
	else:
		return renderError(request, 'Unknown', message='Такого номера не существует')
	return render(request, 'users/profile.html', context={'profile': profile})




