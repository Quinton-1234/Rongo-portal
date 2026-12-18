import pathlib
p = pathlib.Path("config/settings.py")
t = p.read_text()
old = """DATABASES = {
    'default': dj_database_url.config(
        default='sqlite:///db.sqlite3',
        conn_max_age=600,
    )
}"""
new = """_db_url = os.environ.get('DATABASE_URL', '').strip()
if _db_url:
    DATABASES = {'default': dj_database_url.parse(_db_url, conn_max_age=600)}
else:
    DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': BASE_DIR / 'db.sqlite3'}}"""
t = t.replace(old, new)
p.write_text(t)
print("FIXED2 DONE")
print(t[t.find('_db_url'):t.find('_db_url')+400])
