from django.contrib import admin

from models.documents.Document import Document
from models.documents.File import File


class DocumentFileInline (admin.TabularInline):
	model = File
	extra = 1
	fields = ("file", "originalName")


@admin.register (Document)
class DocumentAdmin(admin.ModelAdmin):
	list_display = ("name", "org", "creationDate", "updateDate")
	list_filter = ("org", "creationDate", "updateDate")
	search_fields = ("name", "description")
	readonly_fields = ("creationDate", "updateDate")
	inlines = [DocumentFileInline]