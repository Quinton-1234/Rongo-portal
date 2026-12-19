import pathlib
p = pathlib.Path("accounts/forms.py")
t = p.read_text()
if "first_name = forms.CharField" not in t:
    # Add required name fields inside RegistrationForm, before class Meta
    t = t.replace(
        "class RegistrationForm",
        'class RegistrationForm(forms.ModelForm):\n    first_name = forms.CharField(max_length=100, required=True, label="First Name")\n    last_name = forms.CharField(max_length=100, required=True, label="Last Name")\nclass RegistrationForm_OLD',
        1
    )
    # Oops - avoid duplicate class, revert that approach: instead just inject fields after class line properly
    # Simpler: undo and do clean insert
    t = t.replace(
        'class RegistrationForm(forms.ModelForm):\n    first_name = forms.CharField(max_length=100, required=True, label="First Name")\n    last_name = forms.CharField(max_length=100, required=True, label="Last Name")\nclass RegistrationForm_OLD',
        'class RegistrationForm(forms.ModelForm):\n    first_name = forms.CharField(max_length=100, required=True, label="First Name")\n    last_name = forms.CharField(max_length=100, required=True, label="Last Name")'
    )
    p.write_text(t)
    print("name fields made required")
else:
    print("already has name fields")
print([l for l in t.splitlines() if "first_name" in l][:6])
