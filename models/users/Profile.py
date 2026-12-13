from django.db import models
#from django.contrib.auth.models import User
from django.conf import settings
from .Organization import Organization
from config.const import ROLES, USER_NAME_MAX_LENGTH

class Profile (models.Model):

	user = models.OneToOneField(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		primary_key = True,
		related_name = 'profile',
		verbose_name="Аккаунт"
	)

	firstName = models.CharField(verbose_name='Имя', max_length=USER_NAME_MAX_LENGTH)
	lastName = models.CharField(verbose_name='Фамилия', max_length=USER_NAME_MAX_LENGTH)
	middleName = models.CharField(verbose_name='Отчество', max_length=USER_NAME_MAX_LENGTH, blank=True, null=True)

	org = models.ForeignKey(Organization, on_delete=models.CASCADE, verbose_name="Организация")

	role = models.CharField(max_length=32, choices=ROLES, default='employee', verbose_name="Роль")

	def __str__ (self):
		return f"{self.lastName} {self.firstName} ({self.org.name})"

	def getFullName (self):
		parts = [self.lastName, self.firstName, self.middleName]
		return ' '.join(part.strip() for part in parts if part and part.strip())
