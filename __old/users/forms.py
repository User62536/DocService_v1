# USERS FORMS
from django import forms
from django.contrib.auth.models import User
from .models import Organization, UserProfile, InviteToken
from specials.constants import LOGIN_MAX_LENGTH, USER_NAME_MAX_LENGTH
#---------------------------------------------------------------------------------

class RegistrationForm(forms.ModelForm):
	username = forms.CharField(label="Логин", max_length=LOGIN_MAX_LENGTH)
	password_first = forms.CharField(widget=forms.PasswordInput, label="Пароль")
	password_second = forms.CharField(widget=forms.PasswordInput, label="Пароль (повторно)")

	name_first = forms.CharField(label='Имя', max_length=USER_NAME_MAX_LENGTH)
	name_last = forms.CharField(label='Фамилия', max_length=USER_NAME_MAX_LENGTH)
	name_middle = forms.CharField(label='Отчество (если есть)', max_length=USER_NAME_MAX_LENGTH, required=False)

	class Meta:
		model = User
		fields = ['username']

	def clean(self):
		data = super().clean()
		password_first = data.get("password_first")
		password_second = data.get("password_second")
		if password_first and password_second and password_first != password_second:
			raise forms.ValidationError('Пароли не совпали')
		return data

#---------------------------------------------------------------------------------

