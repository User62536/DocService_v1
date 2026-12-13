from django.contrib.auth.models import User
from models.users.Profile import Profile
from models.users.Organization import Organization
from models.users.InviteToken import InviteToken
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from errors import renderError

@login_required
def orgView (request, orgID=None):
	if orgID != None:
		try:
			org = Organization.objects.get(id=orgID)
		except Exception:
			return renderError(request, 'Unknown')
	else:
		return renderError(request, 'Unknown', message='Такого номера не существует')

	members = Profile.objects.filter(org=org)

	totalMembers = members.count()

	managers = members.filter(role='manager')
	moderators = members.filter(role='moderator')
	redactors = members.filter(role='redactor')
	employees = members.filter(role='employee')

	context = {
		'org': org,
		'totalMembers': totalMembers,
		'managers': managers,
		'moderators': moderators,
		'redactors': redactors,
		'employees': employees,
	}
	return render(request, 'users/orgPage.html', context=context)

@login_required
def orgInvites (request, orgID):
	if orgID != None:
		try:
			org = Organization.objects.get(id=orgID)
		except Exception:
			return renderError(request, 'Unknown')
	else:
		return renderError(request, 'Unknown', message='Такого номера не существует')
	if request.user.profile.org != org or request.user.profile.role not in ['manager']:
		return renderError(request, 'Unknown', message='Нет доступа')

	if request.method == 'POST':
		action = request.POST.get('action')
		if action == 'add':
			InviteToken.objects.create(
				org=org,
				creator = request.user,
				creatorNameLog = request.user.profile.getFullName(),
			)
		elif action == 'delete':
			inviteCode = request.POST.get('invite')
			invite = InviteToken.objects.filter(code=inviteCode).first()
			if invite and invite.activated == False:
				invite.delete()
		return redirect(request.path)


	invites = InviteToken.objects.filter(org=org)

	context = {
		'org': org,
		'active': invites.filter(activated=False),
		'activated': invites.filter(activated=True),
	}


	return render(request, 'users/orgInvites.html', context=context)

