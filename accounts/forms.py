from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from .models import User

ALLOWED_DOMAIN = "rongouniversity.ac.ke"

class RegistrationForm(UserCreationForm):
    password1 = forms.CharField(label="Password", min_length=5, widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", min_length=5, widget=forms.PasswordInput)
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    registration_number = forms.CharField(max_length=40)
    programme = forms.CharField(max_length=180)
    year_of_study = forms.ChoiceField(choices=[
        ("First Year", "First Year"), ("Second Year", "Second Year"),
        ("Third Year", "Third Year"), ("Fourth Year", "Fourth Year"),
        ("Fifth Year", "Fifth Year"),
    ])

    class Meta:
        model = User
        fields = ("first_name", "last_name", "registration_number", "gender", "phone",
                  "programme", "year_of_study", "password1", "password2")


    def clean_registration_number(self):
        return self.cleaned_data["registration_number"].strip().lower()

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = None
        user.email = (self.cleaned_data.get("email") or "").strip().lower() or self.cleaned_data["registration_number"].strip().lower().replace("/", "-") + "@noemail.local"
        user.is_active = True
        user.email_verified = True
        user.role = "student"
        if commit:
            user.save()
        return user

class RegistrationLoginForm(AuthenticationForm):
    username = forms.CharField(label="Registration Number", max_length=40)
    def clean_username(self):
        return self.cleaned_data.get("username", "").strip().lower()

class EmailLoginForm(RegistrationLoginForm):
    pass


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "profile_picture", "last_name", "profile_picture", "phone", "date_of_birth", "gender", "campus"]
