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
if not User.objects.filter(registration_number=reg).exists():
    User.objects.create_superuser(registration_number=reg, email=email, password=pwd, first_name="Admin", last_name="User", programme="Admin", year_of_study="Staff")
    print("SUPERUSER CREATED:", reg)
else:
    print("ALREADY EXISTS:", reg)
