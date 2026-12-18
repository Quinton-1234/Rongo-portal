import pathlib
# 1. MODEL - add profile_picture after phone field
p = pathlib.Path("accounts/models.py")
t = p.read_text()
if "profile_picture" not in t:
    t = t.replace('phone = models.CharField(max_length=30, blank=True)', 'phone = models.CharField(max_length=30, blank=True)\n    profile_picture = models.ImageField(upload_to="profile_pics/", null=True, blank=True)')
    p.write_text(t)
print("MODEL OK")
# 2. SETTINGS - MEDIA
s = pathlib.Path("config/settings.py")
u = s.read_text()
if "MEDIA_URL" not in u:
    u += '\nMEDIA_URL = "/media/"\nMEDIA_ROOT = BASE_DIR / "media"\n'
    s.write_text(u)
print("SETTINGS OK")
# 3. ADMIN - add to Personal Info fieldset + add_fieldsets
a = pathlib.Path("accounts/admin.py")
v = a.read_text()
v = v.replace('"campus", "phone"', '"campus", "phone", "profile_picture"')
a.write_text(v)
print("ADMIN OK")
# 4. DASHBOARD - picture circle above Welcome box
d = pathlib.Path("templates/accounts/dashboard.html")
w = d.read_text()
old = '<div style="border:1px solid #ddd;'
pic = '{% if user.profile_picture %}<img src="{{ user.profile_picture.url }}" style="width:110px;height:110px;object-fit:cover;border-radius:50%;border:3px solid #2356c8;display:block;margin-bottom:10px;">{% else %}<div style="width:110px;height:110px;border-radius:50%;background:#2356c8;color:white;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:bold;margin-bottom:10px;">{{ user.first_name|default:"?"|slice:":1" }}{{ user.last_name|default:""|slice:":1" }}</div>{% endif %}\n<div style="border:1px solid #ddd;'
if "user.profile_picture" not in w:
    w = w.replace(old, pic, 1)
    d.write_text(w)
print("TEMPLATE OK")
