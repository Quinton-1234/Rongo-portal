from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('registration_number', 'first_name', 'last_name', 'email', 'programme', 'year_of_study', 'is_staff', 'is_active', 'last_login', 'date_joined')
    list_filter = ('programme', 'year_of_study', 'is_staff', 'is_active')
    search_fields = ('registration_number', 'first_name', 'last_name', 'email')
    ordering = ('-last_login',)
    fieldsets = UserAdmin.fieldsets + (
        ('Student Info', {'fields': ('registration_number', 'programme', 'year_of_study')}),
    )
