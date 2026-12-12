# USERS VIEWS
from django.shortcuts import render, redirect, get_object_or_404
from .models import Organization, UserProfile, InviteToken
from django.http import HttpResponse
from specials.errors import displayError
from .forms import RegistrationForm
from django.contrib.auth import login
from django.contrib.auth.models import User
import uuid
#---------------------------------------------------------------------------------

def registration(request, token=None):
	#проверка что токен uuid
	try:
		uuid.UUID(token)
	except ValueError:
		return displayError(request,
		header='Неправильный формат ссылки-приглашения',
		message=f'"{token}" не является кодом приглашения',
		path_text='Вернуться на главную',
		path='%home'
		)

	# первый в поиске
	invite = InviteToken.objects.filter(token=token).first()


	#если нет или использован - ошибка
	if not invite or invite.activated:
		return displayError(request,
		header='Данная ссылка-приглашение уже использована или её не существует',
		message=f'Кто-то уже использовал данную ссылку для регистрации или приглашения с таким кодом не существует',
		path_text='Вернуться на главную',
		path='%home'
		)

	if request.method == 'POST':
		form = RegistrationForm(request.POST)
		if form.is_valid():
			#Пользователь
			user = form.save(commit=False)
			user.set_password(form.cleaned_data['password_first'])
			user.save()

			#Профиль
			UserProfile.objects.create(
				user=user,
				organization=invite.organization,
				name_first=form.cleaned_data['name_first'],
				name_last=form.cleaned_data['name_last'],
				name_middle=form.cleaned_data.get('name_middle')
			)

			invite.activated = True
			invite.info_user = user
			invite.save()

			login(request, user)

			return redirect('home')
	else:
		form = RegistrationForm()

	return render(request, 'users/registration.html', {'form': form, 'invite': invite})

#---------------------------------------------------------------------------------

def profile(request, user_id=None):
	#Пользователь
	if user_id != None:
		try:
			user = User.objects.get(id=user_id)
		except Exception:
			return displayError(request,
			header='Данного пользователя не сещуствует',
			message=f'Пользователь с таким айди не найден',
			path_text='Вернуться на главную',
			path='%home'
			)
	else:
	   return displayError(request,
			header='Данного пользователя не сещуствует',
			message=f'Пользователь с таким айди не найден',
			path_text='Вернуться на главную',
			path='%home'
			)
	#Профиль
	try:
		profile = user.profile
	except Exception:
		return displayError(request,
		header='Ошибка загрузки профиля',
		message=f'Профиля с таким айди нет',
		path_text='Вернуться на главную',
		path='%home'
		)


	return render(request, 'users/profile.html', context={'profile': profile})

#---------------------------------------------------------------------------------

def organization(request, org_id):
	try:
		organization = Organization.objects.get(id=org_id)
	except Exception:
		return displayError(request,
		header='Ошибка загрузки организации',
		message=f'Организации с таким номер нет',
		path_text='Вернуться на главную',
		path='%home'
		)

	members = UserProfile.objects.filter(organization=organization)

	total_members = members.count()

	managers = members.filter(role='manager')
	moderators = members.filter(role='moderator')
	redactors = members.filter(role='redactor')
	employees = members.filter(role='employee')

	data = {
		'organization': organization,
		'total_members': total_members,
		'managers': managers,
		'moderators': moderators,
		'redactors': redactors,
		'employees': employees,
	}


	return render(request, 'users/organization.html', context=data)

#---------------------------------------------------------------------------------
def organization_invites (request, org_id):
	try:
		organization = Organization.objects.get(id=org_id)
	except Exception:
		return displayError(request,
		header='Ошибка загрузки организации',
		message=f'Организации с таким номер нет',
		path_text='Вернуться на главную',
		path='%home'
		)

	if (not request.user.is_authenticated) or request.user.profile.organization != organization or request.user.profile.role != 'manager':
		return displayError(request,
		header='Отсутсвует доступ к данной странице',
		path_text='Вернуться на главную',
		path='%home'
		)

	if request.method == 'POST':
		action = request.POST.get('action')
		if action == 'create':
			if request.user.profile.organization == organization and request.user.profile.role == 'manager':
				InviteToken.objects.create(
					organization=organization,
					info_creator=request.user,
					info_creator_name=f'{request.user.profile.name_last} {request.user.profile.name_first} {request.user.profile.name_middle}'
				)
		elif action == 'delete':
			invite_id = request.POST.get('invite_id')
			if invite_id:
				invite = get_object_or_404(InviteToken, id=invite_id, organization=organization)
				invite.delete()

		return redirect('users_organization_invites', org_id=organization.id)

	invites = InviteToken.objects.filter(organization=organization, activated=False)

	return render(request, 'users/invites.html', context={'organization': organization, 'invites': invites})

#--------------------------------------------------------------------------------




