from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from .models import User

ALLOWED_DOMAIN = "rongouniversity.ac.ke"

class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()
    registration_number = forms.CharField(max_length=40)
    programme = forms.CharField(max_length=180)
    year_of_study = forms.ChoiceField(choices=[
        ("First Year", "First Year"), ("Second Year", "Second Year"),
        ("Third Year", "Third Year"), ("Fourth Year", "Fourth Year"),
        ("Fifth Year", "Fifth Year"),
    ])

    class Meta:
        model = User
        fields = ("first_name", "last_name", "email", "registration_number",
                  "programme", "year_of_study", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if email.rsplit("@", 1)[-1] != ALLOWED_DOMAIN:
            raise ValidationError("Use your official @rongouniversity.ac.ke email address.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = None
        user.email = self.cleaned_data["email"]
        user.is_active = False
        user.email_verified = False
        user.role = "student"
        if commit:
            user.save()
        return user

class RegistrationLoginForm(AuthenticationForm):
    username = forms.CharField(label="Registration Number", max_length=40)

class EmailLoginForm(RegistrationLoginForm):
    pass
