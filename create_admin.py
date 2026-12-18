import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
u, created = User.objects.get_or_create(username='ADMIN/001/26', defaults={'is_staff': True, 'is_superuser': True, 'is_active': True})
u.set_password('Admin@2026')
u.is_staff = True
u.is_superuser = True
u.is_active = True
u.save()
print('ADMIN READY')
