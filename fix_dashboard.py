import pathlib
base = pathlib.Path.home() / "rongo-portal-project/rongo_university_portal/accounts"
# 1. Backup + new dashboard
dash = base / "templates/accounts/dashboard.html"
dash.write_text(dash.read_text().replace(".bak","") if False else "")
print("BACKUP...")
import shutil
shutil.copy(dash, str(dash)+".bak")

dash.write_text("""{% extends "base.html" %}
{% block content %}
<h2>Welcome, {{ user.first_name|default:user.username }}</h2>
<p><b>Registration:</b> {{ user.profile.registration_number|default:"BIT/9700/26" }} | <b>Programme:</b> {{ user.profile.programme|default:"BIT" }} | <b>Year:</b> {{ user.profile.year_of_study|default:"Year 1" }}</p>

<h3>🎓 ACADEMIC</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin-bottom:20px">
<a href="{% url 'course_registration' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>📚 Course Registration</b></a>
<a href="{% url 'timetable' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>🗓️ Timetable</b></a>
<a href="{% url 'academic_requisition' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>📝 Academic Requisition</b></a>
<a href="{% url 'evaluations' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>⭐ Course Evaluations</b></a>
<a href="{% url 'gown' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>🎓 Gown & Graduation Request</b></a>
<a href="{% url 'clearance_request' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>✅ Clearance Request</b></a>
</div>

<h3>📖 THESIS</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin-bottom:20px">
<a href="{% url 'supervisor_nomination' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>👨‍🏫 Supervisor Nomination</b></a>
<a href="{% url 'supervisor_profile' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>👤 Supervisor Profile</b></a>
<a href="{% url 'thesis_dashboard' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>📖 Thesis Dashboard</b></a>
</div>

<h3>💰 FINANCIAL</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin-bottom:20px">
<a href="{% url 'pay-fee' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>💳 Pay Fee</b></a>
<a href="{% url 'fee_statement' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>🧾 Fee Statement</b></a>
<a href="{% url 'receipts' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>🧑‍💼 Receipts</b></a>
</div>

<h3>📝 EXAMINATION</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin-bottom:20px">
<a href="{% url 'exam-card' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>🪪 Exam Card</b></a>
<a href="{% url 'transcript' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>📜 Transcript</b></a>
</div>

<h3>⚙️ ACCOUNT</h3>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin-bottom:20px">
<a href="{% url 'settings_page' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>⚙️ Settings</b></a>
<a href="{% url 'rules' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>📜 Rules</b></a>
<a href="{% url 'logout' %}" style="border:1px solid #ddd;padding:16px;border-radius:10px;text-decoration:none;color:#111"><b>🚪 Log Out</b></a>
</div>
{% endblock %}
""")

# 2. Create missing templates
pages = {
 "course_registration": "Course Registration",
 "academic_requisition": "Academic Requisition",
 "clearance_request": "Clearance Request",
 "supervisor_nomination": "Supervisor Nomination",
 "supervisor_profile": "Supervisor Profile",
 "thesis_dashboard": "Thesis Dashboard",
 "fee_statement": "Fee Statement",
 "receipts": "Receipts",
 "transcript": "Transcript",
}
for slug, title in pages.items():
    p = base / f"templates/accounts/{slug}.html"
    if not p.exists():
        p.write_text('{% extends "base.html" %}\n{% block content %}\n<h2>'+title+'</h2>\n<p>This page is coming soon. Your data for <b>'+title+'</b> will appear here.</p>\n<a href="{% url \'dashboard\' %}">← Back to Dashboard</a>\n{% endblock %}\n')
        print("CREATED", slug)

# 3. Patch urls.py
u = base / "urls.py"
t = u.read_text()
if "TemplateView" not in t:
    t = t.replace("from django.urls import path", "from django.urls import path\nfrom django.views.generic import TemplateView")
new_paths = ""
for slug in pages:
    if slug not in t:
        new_paths += f'    path("{slug.replace("_","-")}/", TemplateView.as_view(template_name="accounts/{slug}.html"), name="{slug}"),\n'
if new_paths:
    t = t.rstrip()
    assert t.endswith("]")
    t = t[:t.rfind("]")] + new_paths + "]\n"
    u.write_text(t)
    print("URLS PATCHED")
print("DONE - run: python manage.py check")
