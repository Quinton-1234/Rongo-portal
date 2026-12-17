import os, django, pathlib
# find settings.py
s = list(pathlib.Path.cwd().rglob("settings.py"))[0]
# project folder = parent of settings.py's parent? settings is in <project>/<project>/settings.py
# try common: <project>.settings where <project> = parent folder name
proj_name = s.parent.name
os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"{proj_name}.settings")
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
reg = os.environ.get("ADMIN_REG", "ADMIN/001/26")
email = os.environ.get("ADMIN_EMAIL", "admin@rongo.ac.ke")
pwd = os.environ.get("ADMIN_PASSWORD", "Admin12345")
if not User.objects.filter(registration_number=reg).exists():
    User.objects.create_superuser(registration_number=reg, email=email, password=pwd, first_name="Admin", last_name="User", programme="Admin", year_of_study="Staff")
    print("SUPERUSER CREATED:", reg)
else:
    u = User.objects.get(registration_number=reg)
    u.set_password(pwd); u.is_superuser=True; u.is_staff=True; u.save()
    print("SUPERUSER RESET:", reg)
