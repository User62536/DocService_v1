from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, get_user_model
from models.users.Profile import Profile
from models.users.Organization import Organization
from models.users.InviteToken import InviteToken
from uuid import UUID
from errors import renderError
from django.utils import timezone
from django.contrib.auth import views

User = get_user_model()

def signUp (request, code=''):
	if code == 'enter-code':
		return renderError(request, 'Unknown', title='используйет ссылку-приглашение', message='Для регистрации нужен код-приглашение')
		#return render(request, 'users/sign-up.html')
	try:
		UUID(code)
	except ValueError:
		return renderError(request, 'Unknown')

	invite = InviteToken.objects.filter(code=code).first()
	if invite is None:
		return renderError(request, 'InviteNotFound')
	if invite.activated == True:
		return renderError(request, 'InviteActivated')

	if request.method == 'POST':
		username = request.POST.get("username", "").strip()
		password = request.POST.get("password", "")
		passwordRepeat = request.POST.get("passwordRepeat", "")

		firstName = request.POST.get("firstName", "").strip()
		lastName = request.POST.get("lastName", "").strip()
		middleName = request.POST.get("middleName", "").strip()

		context = {
			'username': username,
			'firstName': firstName,
			'lastName': lastName,
			'middleName': middleName,
		}

		if not username or not password or not passwordRepeat or not firstName or not lastName:
			context['error'] = 'Не все обязательные поля заполнены'
			return render(request, 'users/sign-up.html', context=context)
		if password != passwordRepeat:
			context['error'] = 'Пароли не совпадают'
			return render(request, 'users/sign-up.html', context=context)
		if len(password) < 8:
			context['error'] = 'Пароль должен быть не короче 8 символов'
			return render(request, 'users/sign-up.html', context=context)
		if User.objects.filter(username__iexact=username).exists():
			context['error'] = 'Такой логин уже сещуствует'
			return render(request, 'users/sign-up.html', context=context)

		user = User.objects.create_user(
			username=username,
			password=password,
			first_name=firstName,
			last_name=lastName,
		)

		Profile.objects.create(
			user=user,
			org=invite.org,
			role='employee',
			firstName=firstName,
			lastName=lastName,
			middleName=middleName or None,
		)

		invite.activated = True
		invite.useDate = timezone.now()
		invite.user = user
		invite.save()

		login(request, user)
		return redirect("home")

	return render(request, 'users/sign-up.html')

def signIn (request):
	if request.method == 'POST':
		username = request.POST.get("username", "").strip()
		password = request.POST.get("password", "")

		user = authenticate(request, username=username, password=password)

		if user is not None:
			login(request, user)
			return redirect('home')
		return render(request, 'users/sign-in.html', {
			'error': 'Неверный логин или пароль',
			'username': username,
		})
	return render(request, 'users/sign-in.html')


def signOut (request, **kwargs):
	return views.LogoutView.as_view(next_page='home')(request, **kwargs)
