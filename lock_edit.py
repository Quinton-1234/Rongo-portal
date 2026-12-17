import pathlib
proj = pathlib.Path.cwd()
# 1. Remove Edit Profile link from Main Dashboard
for p in proj.rglob("dashboard.html"):
    t = p.read_text()
    if "Edit Profile" in t or "settings_page" in t:
        # remove the Edit Profile <a> line
        lines = [l for l in t.splitlines() if "Edit Profile" not in l and "settings_page" not in l]
        t = "\n".join(lines)
        # add read-only note
        t = t.replace("Open Services Dashboard", "To update your information, contact Admin.\\n<br><br>Open Services Dashboard")
        p.write_text(t)
        print("DASHBOARD LOCKED:", p)
# 2. Make Settings page read-only - replace form with view-only
for p in proj.rglob("*.html"):
    if "settings" in p.name.lower():
        t = p.read_text()
        # disable all inputs
        t = t.replace("<input", "<input disabled")
        t = t.replace("<select", "<select disabled")
        t = t.replace("<button", "<!-- <button")
        # add admin-only note at top
        t = "<p style='background:#fef3c7;padding:12px;border-radius:8px'>🔒 Only Admin can edit information. Contact Admin to update your details.</p>\n" + t
        p.write_text(t)
        print("SETTINGS LOCKED:", p)
# 3. Block POST to settings in views - students can't save even by trick
v = proj/"accounts"/"views.py"
t = v.read_text()
if "Only Admin can edit" not in t:
    # Insert guard at start of settings view if it exists - find def settings
    import re
    t = re.sub(
        r"(def settings_page.*?request.*?:\n)",
        r"\1    if request.method == 'POST' and not request.user.is_staff:\n        return redirect('dashboard')  # Only Admin can edit\n",
        t, count=1, flags=re.S
    )
    v.write_text(t)
    print("VIEWS GUARD ADDED - verify manually")
print("DONE")
