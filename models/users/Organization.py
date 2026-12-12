from django.db import models
from config.const import ORG_NAME_MAX_LENGTH

class Organization (models.Model):

	name = models.CharField(verbose_name='Название', max_length=ORG_NAME_MAX_LENGTH)

	def __str__ (self):
		return self.name