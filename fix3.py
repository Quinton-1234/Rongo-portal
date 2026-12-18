import pathlib, re
p = pathlib.Path("accounts/forms.py")
t = p.read_text()
# Only inside RegistrationForm: insert email/DOB/gender/phone after last_name
t2, n = re.subn(r'(class RegistrationForm.*?fields\s*=\s*\(\s*"first_name",\s*"last_name",\s*)"registration_number",', r'\1"email", "registration_number", "date_of_birth", "gender", "phone",', t, count=1, flags=re.S)
print("fields replaced:", n)
t = t2
# Use real email if typed, else fake fallback
t = t.replace('user.email = self.cleaned_data["registration_number"].strip().lower().replace("/", "-") + "@noemail.local"', 'user.email = (self.cleaned_data.get("email") or "").strip().lower() or self.cleaned_data["registration_number"].strip().lower().replace("/", "-") + "@noemail.local"')
p.write_text(t)
