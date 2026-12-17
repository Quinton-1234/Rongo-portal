import pathlib
p = pathlib.Path("config/settings.py")
t = p.read_text()
old = '"django.middleware.security.SecurityMiddleware",'
new = '"django.middleware.security.SecurityMiddleware",\n    "whitenoise.middleware.WhiteNoiseMiddleware",'
if "WhiteNoiseMiddleware" not in t:
    t = t.replace(old, new)
    p.write_text(t)
    print("added")
else:
    print("already there")
