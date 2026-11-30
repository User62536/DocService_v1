from django.contrib import admin
from .models import Organization, UserProfile, InviteToken
#---------------------------------------------------------------------------------

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    

#---------------------------------------------------------------------------------

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'name_last', 'name_first', 'organization', 'role')
    list_filter = ('organization', 'role')

#---------------------------------------------------------------------------------

@admin.register(InviteToken)
class InviteTokenAdmin(admin.ModelAdmin):
    list_display = ('token', 'organization', 'activated', 'info_creator_name', 'info_data')
    list_filter = ('organization', 'activated')
