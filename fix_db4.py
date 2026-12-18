import pathlib, re
p = pathlib.Path("config/settings.py")
t = p.read_text()
# Replace EVERYTHING from DATABASES = up to AUTH_PASSWORD_VALIDATORS with clean block
t = re.sub(
    r"DATABASES.*?AUTH_PASSWORD_VALIDATORS",
    """DATABASES = {
    'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': BASE_DIR / 'db.sqlite3'}
}
if os.environ.get('DATABASE_URL', '').strip():
    DATABASES['default'] = dj_database_url.parse(os.environ.get('DATABASE_URL').strip(), conn_max_age=600)

AUTH_PASSWORD_VALIDATORS""",
    t,
    flags=re.DOTALL
)
p.write_text(t)
print("FIXED4 CLEAN")
# Verify it compiles
import py_compile
py_compile.compile(str(p), doraise=True)
print("PYTHON OK - NO SYNTAX ERROR")
