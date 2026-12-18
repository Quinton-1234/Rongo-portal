import pathlib, re
p = pathlib.Path("config/settings.py")
lines = p.read_text().splitlines()
# Find DATABASES block start and end - replace lines 40-55 safely
t = p.read_text()
# Remove any broken _db_url lines
t = t.replace("_db_url = os.environ.get('DATABASE_URL', '').strip()", "")
t = t.replace("if _db_url:", "if os.environ.get('DATABASE_URL', '').strip():")
t = t.replace("DATABASES = {'default': dj_database_url.parse(_db_url, conn_max_age=600)}", "DATABASES = {'default': dj_database_url.parse(os.environ.get('DATABASE_URL').strip(), conn_max_age=600)}")
# Remove duplicate broken if blocks if any
p.write_text(t)
print("FIXED3")
# Show lines 38-55
for i, l in enumerate(p.read_text().splitlines()[35:60], start=36):
    print(i, l)
