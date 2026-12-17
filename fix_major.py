import pathlib, shutil
proj = pathlib.Path.cwd()
tmpl = list(proj.rglob("dashboard.html"))[0].parent
print("TMPL:", tmpl)
dash = tmpl/"dashboard.html"
# 1. Move current 5-section dashboard to services page
services = tmpl/"services_dashboard.html"
shutil.copy(dash, services)
t = services.read_text()
t = t.replace("Welcome,", "Services Dashboard - Welcome,")
# Back link in services goes to main dashboard
services.write_text(t)
print("SERVICES CREATED")
# 2. New MAIN dashboard = Profile / Basic Info
dash.write_text("""{% extends "base.html" %}
{% block content %}
<h2>Welcome, {{ user.first_name|default:user.username }} {{ user.last_name|default:'' }}</h2>
<div style="border:1px solid #ddd;border-radius:12px;padding:20px;max-width:600px;background:#f9fafb">
<h3>👤 Student Profile - Basic Information</h3>
<table cellpadding="8" style="width:100%">
<tr><td><b>Full Name:</b></td><td>{{ user.first_name|default:user.username }} {{ user.last_name|default:'' }}</td></tr>
<tr><td><b>Registration Number:</b></td><td>{{ user.username }}</td></tr>
<tr><td><b>Date of Birth:</b></td><td>{{ user.profile.date_of_birth|default:"Not Set" }}</td></tr>
<tr><td><b>Gender:</b></td><td>{{ user.profile.gender|default:"Not Set" }}</td></tr>
<tr><td><b>Campus:</b></td><td>{{ user.profile.campus|default:"Rongo University - Main Campus" }}</td></tr>
<tr><td><b>Programme:</b></td><td>{{ user.profile.programme|default:"BIT" }}</td></tr>
<tr><td><b>Year of Study:</b></td><td>{{ user.profile.year_of_study|default:"Year 1" }}</td></tr>
<tr><td><b>Email:</b></td><td>{{ user.email|default:"Not Set" }}</td></tr>
<tr><td><b>Phone:</b></td><td>{{ user.profile.phone|default:"Not Set" }}</td></tr>
</table>
</div>
<br>
<a href="{% url 'services_dashboard' %}" style="background:#2563eb;color:white;padding:14px 24px;border-radius:10px;text-decoration:none;font-size:18px;display:inline-block">📋 Open Services Dashboard →</a>
<a href="{% url 'settings_page' %}" style="margin-left:12px">✏️ Edit Profile</a>
<p style="margin-top:16px;color:#666">Your services - Academic, Thesis, Financial, Examination, Account - are inside the Services Dashboard.</p>
{% endblock %}
""")
print("MAIN DASHBOARD REWRITTEN")
# 3. Add services URL
u = proj/"accounts"/"urls.py"
ut = u.read_text()
if "services_dashboard" not in ut:
    ut = ut.rstrip()
    ut = ut[:ut.rfind("]")] + '    path("services/", TemplateView.as_view(template_name="accounts/services_dashboard.html"), name="services_dashboard"),\n]\n'
    u.write_text(ut)
    print("URL ADDED")
print("DONE")
