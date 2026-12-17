import pathlib
p = pathlib.Path("config/settings.py")
t = p.read_text()
if "whitenoise" not in t.lower():
    t = t.replace("'django.middleware.security.SecurityMiddleware',", "'django.middleware.security.SecurityMiddleware',\n    'whitenoise.middleware.WhiteNoiseMiddleware',")
if "STATIC_URL" not in t:
    t = t.replace('STATIC_ROOT', 'STATIC_URL = "/static/"\nSTATIC_ROOT')
if "STORAGES" not in t:
    t += "\nSTORAGES = {'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage'}}\n"
p.write_text(t)
print("settings fixed")
# add to requirements
r = pathlib.Path("requirements.txt")
rt = r.read_text() if r.exists() else ""
if "whitenoise" not in rt.lower():
    r.write_text(rt.strip() + "\nwhitenoise\n")
    print("requirements fixed")
