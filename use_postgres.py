import pathlib, os

# 1. Find settings.py
candidates = list(pathlib.Path(".").rglob("settings.py"))
print(candidates)
p = candidates[0]
t = p.read_text()

# 2. Add dj-database-url import
if "dj_database_url" not in t:
    t = t.replace("import os", "import os\nimport dj_database_url")

# 3. Replace DATABASES
old_start = t.find("DATABASES =")
old_end = t.find("\n\n", old_start)
new_db = """DATABASES = {
    'default': dj_database_url.config(
        default='sqlite:///db.sqlite3',
        conn_max_age=600,
    )
}"""
t = t[:old_start] + new_db + t[old_end:]

p.write_text(t)
print("SETTINGS UPDATED:", p)

# 4. Requirements
r = pathlib.Path("requirements.txt")
req = r.read_text() if r.exists() else ""
if "dj-database-url" not in req:
    req += "\ndj-database-url\npsycopg2-binary\n"
    r.write_text(req)
print("REQUIREMENTS UPDATED")
