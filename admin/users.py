from django.contrib import admin

from models.users.InviteToken import InviteToken
from models.users.Organization import Organization
from models.users.Profile import Profile


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
	list_display = ("id", "name")
	search_fields = ("name",)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
	list_display = ("user", "lastName", "firstName", "org", "role")
	list_filter = ("org", "role")
	search_fields = ("lastName", "firstName", "user__username")


@admin.register(InviteToken)
class InviteTokenAdmin(admin.ModelAdmin):
	list_display = ("code", "org", "activated", "creationDate", "useDate")
	list_filter = ("org", "activated")
	readonly_fields = ("code", "creationDate", "useDate")