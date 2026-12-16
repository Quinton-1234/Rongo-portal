import pathlib, re

# --- 1. FORMS ---
p = pathlib.Path("accounts/forms.py")
t = p.read_text()
t = t.replace('    email = forms.EmailField()\n', '')
t = t.replace('"email", ', '')
t = t.replace("'email', ", '')
# remove clean_email method
t = re.sub(r'    def clean_email\(self\):.*?return email\n', '', t, flags=re.DOTALL)
# password 5 chars
t = t.replace(
    'class RegistrationForm(UserCreationForm):',
    'class RegistrationForm(UserCreationForm):\n    password1 = forms.CharField(label="Password", min_length=5, widget=forms.PasswordInput)\n    password2 = forms.CharField(label="Confirm Password", min_length=5, widget=forms.PasswordInput)'
)
# save: no email input, active immediately
t = t.replace('user.email = self.cleaned_data["email"]', 'user.email = self.cleaned_data["registration_number"].strip().lower().replace("/", "-") + "@noemail.local"')
t = t.replace('user.is_active = False', 'user.is_active = True')
t = t.replace('user.email_verified = False', 'user.email_verified = True')
# normalise reg number to lowercase
t = t.replace(
    '    def save(self, commit=True):',
    '    def clean_registration_number(self):\n        return self.cleaned_data["registration_number"].strip().lower()\n\n    def save(self, commit=True):'
)
# login: also lowercase
t = t.replace(
    'username = forms.CharField(label="Registration Number", max_length=40)',
    'username = forms.CharField(label="Registration Number", max_length=40)\n    def clean_username(self):\n        return self.cleaned_data.get("username", "").strip().lower()'
)
p.write_text(t)
print("forms.py fixed")

# --- 2. MODELS ---
p = pathlib.Path("accounts/models.py")
t = p.read_text()
t = t.replace('REQUIRED_FIELDS = ["email"]', 'REQUIRED_FIELDS = []')
# manager: don't require email
t = t.replace('if not email:\n            raise ValueError("Users must have an email address")', 'email = email or (kwargs.get("registration_number", "user").replace("/", "-") + "@noemail.local")')
p.write_text(t)
print("models.py fixed")

# --- 3. VIEWS - skip verification email ---
p = pathlib.Path("accounts/views.py")
t = p.read_text()
# remove verify-email block in login: if not email_verified
t = re.sub(r'        if not form\.get_user\(\)\.email_verified:.*?form\.add_error.*?\n', '', t, flags=re.DOTALL)
p.write_text(t)
print("views.py fixed")

# --- 4. SETTINGS - allow 5-char passwords ---
for name in ["rongo_university_portal/settings.py", "rongo_portal_project/settings.py"]:
    p = pathlib.Path(name)
    if p.exists():
        t = p.read_text()
        # disable Django's 8-char validator
        t = re.sub(r'AUTH_PASSWORD_VALIDATORS = \[.*?\]', 'AUTH_PASSWORD_VALIDATORS = []', t, flags=re.DOTALL)
        p.write_text(t)
        print(f"{name} fixed")
        break
print("DONE")
