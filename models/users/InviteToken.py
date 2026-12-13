from django.db import models
#from django.contrib.auth.models import User
from django.conf import settings
from config.const import USER_NAME_MAX_LENGTH
from .Organization import Organization
from uuid import uuid4

class InviteToken (models.Model):

	code = models.UUIDField(
		default=uuid4,
		unique=True,
		editable=False,
		verbose_name="Код-приглашение"
	)

	activated = models.BooleanField(
		default=False,
		verbose_name="Использован"
	)

	org = models.ForeignKey(
		Organization,
		on_delete=models.CASCADE,
		verbose_name="Организация"
	)

	creationDate = models.DateTimeField(
		auto_now_add=True,
		verbose_name="Дата создания"
	)
	useDate = models.DateTimeField(
		blank=True,
		null=True,
		verbose_name="Дата использования"
	)

	creatorNameLog = models.CharField(
		max_length=(USER_NAME_MAX_LENGTH*3+2),
		blank=True,
		verbose_name="Имя создателя"
	)

	creator = models.ForeignKey(
		settings.AUTH_USER_MODEL, 
		on_delete=models.SET_NULL,
		blank=True,
		null=True,
		related_name='creator',
		verbose_name="Пригласил"
	)

	user = models.OneToOneField(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		blank=True,
		null=True,
		related_name='user',
		verbose_name="Использовал"
	)

	def __str__ (self):
		status = "Использовано" if self.activated else "Активно"
		return f"Приглашение в {self.org.name} от {self.creatorNameLog} [{status}]"
