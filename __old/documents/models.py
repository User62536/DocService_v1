# DOCUMENTS MODELS
from django.db import models
from django.contrib.auth.models import User
from specials.constants import DOCUMENT_NAME_MAX_LENGTH, FILE_NAME_MAX_LENGTH
from users.models import Organization
import os
#---------------------------------------------------------------------------------

class Document (models.Model):
	name = models.CharField(max_length=DOCUMENT_NAME_MAX_LENGTH, verbose_name='Название документа')
	description = models.TextField(blank=True, null=True, verbose_name='Описание документа')

	data_update = models.DateTimeField(auto_now=True, verbose_name='Дата последнего обновления')

	organization = models.ForeignKey(
		Organization, 
		on_delete=models.CASCADE, 
		related_name='documents', 
		verbose_name='Организация'
	)

	def __str__ (self):
		return f'{self.name} ({self.organization.name})'

#---------------------------------------------------------------------------------

class DocumentFile (models.Model):

	document = models.ForeignKey(
		Document, 
		on_delete=models.CASCADE, 
		related_name='files', 
		verbose_name='Документ'
	)

	file = models.FileField(upload_to='documents_storage/', verbose_name='Файл')
	original_name = models.CharField(max_length=256, blank=True, verbose_name="Имя файла")

	@property
	def file_format(self):
		if self.file:
			ext = os.path.splitext(self.file.name)[1]
			return ext.replace('.', '').upper()
		return ''

	def __str__(self):
		return f'Файл [{self.file_format}] для "{self.document.name}"'


