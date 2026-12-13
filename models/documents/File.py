from django.db import models
from .Document import Document
from config.const import FILE_NAME_MAX_LENGTH

class File (models.Model):
	document = models.ForeignKey(
		Document,
		on_delete=models.CASCADE,
		related_name="files",
		verbose_name="Документ",
	)

	file = models.FileField(upload_to="documents_storage/", verbose_name="Файл")

	originalName = originalName = models.CharField(
		max_length=FILE_NAME_MAX_LENGTH, blank=True, verbose_name="Имя",
	)

	@property
	def displayName (self):
		if self.originalName:
			return originalName
		return 'file.unknown'

	def __str__ (self):
		return self.originalName
