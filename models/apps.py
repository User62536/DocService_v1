from django.apps import AppConfig

class ModelsConfig(AppConfig):
	default_auto_field = "django.db.models.BigAutoField"
	name = "models"

	def ready(self):
		import admin.users
		import admin.documents
		from .users import InviteToken, Organization, Profile
		from .documents import Document, File