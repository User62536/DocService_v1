from django.contrib import admin
from .models import Document, DocumentFile

class DocumentFileInline(admin.TabularInline):
    model = DocumentFile
    extra = 1
    readonly_fields = ('file_format',)

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'organization')
    #list_filter = ('organization', )
    search_fields = ('name', 'description')
    inlines = [DocumentFileInline]
