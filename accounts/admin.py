from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    actions = []
    def has_delete_permission(self, request, obj=None):
        return False
    def has_add_permission(self, request):
        return request.user.is_superuser
    list_display = ("registration_number", "first_name", "last_name", "email", "programme", "year_of_study", "gender", "campus", "is_staff", "last_login", "is_active")
    search_fields = ("registration_number", "first_name", "last_name", "email")
    list_filter = ("programme", "year_of_study", "gender", "campus")
    ordering = ("registration_number",)
    fieldsets = (
        (None, {"fields": ("registration_number", "password")}),
        ("Personal Info", {"fields": ("first_name", "last_name", "email", "date_of_birth", "gender", "campus", "phone", "profile_picture")}),
        ("Academic", {"fields": ("programme", "year_of_study", "role", "email_verified")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {"fields": ("registration_number", "password1", "password2", "first_name", "last_name", "email", "date_of_birth", "gender", "phone", "campus", "programme", "year_of_study")}),
    )
