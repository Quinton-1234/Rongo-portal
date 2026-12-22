import pathlib, re
f = pathlib.Path("config/settings.py")
t = f.read_text()
new = """AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {'min_length': 5},
    },
]"""
t2 = re.sub(r"AUTH_PASSWORD_VALIDATORS\s*=\s*\[.*?\n\]", new, t, flags=re.S)
f.write_text(t2)
print("fixed config/settings.py")
