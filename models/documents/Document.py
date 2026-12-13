from django.db import models
from models.users.Organization import Organization
from config.const import DOCUMENT_NAME_MAX_LENGTH

class Document (models.Model):
	name = models.CharField(max_length=DOCUMENT_NAME_MAX_LENGTH, verbose_name="Название")
	description = models.TextField(blank=True, null=True, verbose_name="Описание")
	org = models.ForeignKey(
		Organization,
		on_delete=models.CASCADE,
		related_name="documents",
		verbose_name="Организация",
	)
	creationDate = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
	updateDate = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

	def __str__ (self):
		return f'{self.name} [{self.org.name}]'
