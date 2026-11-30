from django.db import models
from django.contrib.auth.models import User
import uuid
#---------------------------------------------------------------------------------

ROLES = [
	('employee', 'Сотрудник'),
	('redactor', 'Редоктор'),
	('moderator', 'Модератор'),
	('manager', 'Управляющий'),
]

ORG_NAME_MAX_LENGTH = 256
USER_NAME_MAX_LENGTH = 64

#---------------------------------------------------------------------------------

class Organization(models.Model):

	name = models.CharField(verbose_name='Название', max_length=ORG_NAME_MAX_LENGTH)

	def __str__ (self):
		return self.name

#---------------------------------------------------------------------------------

class UserProfile (models.Model):

	 # чтобы указывать user.profile.var

	user = models.OneToOneField(
		User,
		on_delete=models.CASCADE,
		related_name = 'profile',
		verbose_name="Аккаунт"
	)

	name_first = models.CharField(verbose_name='Имя', max_length=USER_NAME_MAX_LENGTH)
	name_last = models.CharField(verbose_name='Фамилия', max_length=USER_NAME_MAX_LENGTH)
	name_middle = models.CharField(verbose_name='Отчество', max_length=USER_NAME_MAX_LENGTH, blank=True, null=True)

	organization = models.ForeignKey(Organization, on_delete=models.CASCADE, verbose_name="Организация")

	role = models.CharField(max_length=32, choices=ROLES, default='employee', verbose_name="Роль")

	def __str__(self):
		return f"{self.name_last} {self.name_first} ({self.organization.name})"

#---------------------------------------------------------------------------------

class InviteToken (models.Model):

	token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, verbose_name="Код-приглашение")

	organization = organization = models.ForeignKey(Organization, on_delete=models.CASCADE, verbose_name="Организация")

	activated = models.BooleanField(default=False, verbose_name="Использован?")

	#информация

	info_data = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

	info_creator_name = models.CharField(max_length=(USER_NAME_MAX_LENGTH*3), blank=True, verbose_name="Имя создателя")

	info_creator = models.ForeignKey(
		User, 
		on_delete=models.SET_NULL,
		null=True,
		related_name='creator',
		verbose_name="Пригласил"
	)

	info_user = models.OneToOneField(
		User,
		on_delete=models.CASCADE,
		blank=True,
		related_name='user',
		verbose_name="Использован"
	)

	def __str__(self):
		status = "Использовано" if self.activated else "Активено"
		return f"Приглашение в {self.organization.name} от {self.info_creator_name} [{status}]"



