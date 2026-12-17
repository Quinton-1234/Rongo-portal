import os, django, pathlib
s = list(pathlib.Path.cwd().rglob("settings.py"))[0]
proj_name = s.parent.name
os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"{proj_name}.settings")
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
reg = "ADMIN/001/26"
email = "admin@rongo.ac.ke"
pwd = "Admin12345"
# If email already exists, just promote that user to admin
user = User.objects.filter(email=email).first() or User.objects.filter(registration_number=reg).first()
if user:
    user.registration_number = reg
    user.email = email
    user.set_password(pwd)
    user.is_staff = True
    user.is_superuser = True
    user.is_active = True
    user.save()
    print("ADMIN UPDATED:", reg)
else:
    User.objects.create_superuser(registration_number=reg, email=email, password=pwd, first_name="Admin", last_name="User", programme="Admin", year_of_study="Staff")
    print("SUPERUSER CREATED:", reg)
