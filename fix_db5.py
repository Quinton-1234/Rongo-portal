import pathlib, re
p = pathlib.Path("config/settings.py")
t = p.read_text()
SP = chr(32)*4
newblock = "DATABASES = {\n" + SP + "'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': BASE_DIR / 'db.sqlite3'}\n}\n"
newblock += "if os.environ.get('DATABASE_URL', '').strip():\n"
newblock += SP + "DATABASES['default'] = dj_database_url.parse(os.environ.get('DATABASE_URL').strip(), conn_max_age=600)\n"
newblock += "\nAUTH_PASSWORD_VALIDATORS"
t = re.sub(r"DATABASES.*?AUTH_PASSWORD_VALIDATORS", newblock, t, flags=re.DOTALL)
p.write_text(t)
print("FIXED5")
import py_compile
py_compile.compile(str(p), doraise=True)
print("PYTHON OK")
