from django.db import models

# Create your models here.

class User (models.Model):
	name_first = models.CharField(verbose_name='Имя', max_length=64)
	name_last = models.CharField(verbose_name='Фамилия', max_length=64)
	name_middle = models.CharField(verbose_name='Отчество', max_length=64)
