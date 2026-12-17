from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('registration_number', 'first_name', 'last_name', 'email', 'programme', 'year_of_study', 'is_staff', 'is_active', 'last_login', 'date_joined')
    list_filter = ('programme', 'year_of_study', 'is_staff', 'is_active')
    search_fields = ('registration_number', 'first_name', 'last_name', 'email')
    ordering = ('-last_login',)

    fieldsets = (
        (None, {'fields': ('registration_number', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Student Info', {'fields': ('programme', 'year_of_study')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('registration_number', 'email', 'first_name', 'last_name', 'programme', 'year_of_study', 'password1', 'password2', 'is_staff', 'is_active'),
        }),
    )
