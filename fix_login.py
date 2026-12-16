import pathlib
# 1. models.py - login with reg number
p = pathlib.Path("accounts/models.py")
t = p.read_text()
t = t.replace('USERNAME_FIELD = "email"', 'USERNAME_FIELD = "registration_number"')
t = t.replace('REQUIRED_FIELDS = ["registration_number"]', 'REQUIRED_FIELDS = ["email"]')
t = t.replace('return self.email', 'return self.registration_number')
p.write_text(t)

# 2. forms.py - change Email field to Reg Number field
p = pathlib.Path("accounts/forms.py")
t = p.read_text()
t = t.replace(
'class EmailLoginForm(AuthenticationForm):\n    username = forms.EmailField(label="Institutional email")',
'class RegistrationLoginForm(AuthenticationForm):\n    username = forms.CharField(label="Registration Number", max_length=40)\n\nclass EmailLoginForm(RegistrationLoginForm):\n    pass'
)
p.write_text(t)

# 3. views.py - use new form
p = pathlib.Path("accounts/views.py")
t = p.read_text()
t = t.replace('EmailLoginForm', 'RegistrationLoginForm')
p.write_text(t)
print("DONE - Now login uses Registration Number")
