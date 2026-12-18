import pathlib
card = """{% extends "base.html" %}
{% block content %}
<style>
@media print { .no-print { display:none !important; } body { background:white; } }
table { border-collapse:collapse; width:100%; }
th, td { border:1px solid #111; padding:8px; font-size:14px; text-align:left; }
th { background:#166534; color:white; }
</style>
<a class="no-print" href="{% url 'dashboard' %}">Back to Dashboard</a>
<h1>Exam Card</h1>
<div style="border:2px solid #111;border-radius:12px;padding:20px;max-width:700px;background:white;">
<p><strong>RONGO UNIVERSITY</strong><br><small>EXAMINATION CARD - Semester 1, 2025/2026</small></p>
{% if user.profile_picture %}<img src="{{ user.profile_picture.url }}" style="width:80px;height:80px;object-fit:cover;border-radius:8px;">{% endif %}
<p><strong>Name:</strong> {{ user.first_name }} {{ user.last_name }} &nbsp;|&nbsp; <strong>Reg No:</strong> {{ user.registration_number }}<br><strong>Programme:</strong> {{ user.programme }} &nbsp;|&nbsp; <strong>Year:</strong> {{ user.year_of_study }} &nbsp;|&nbsp; <strong>Status:</strong> Cleared</p>
<table>
<tr><th>Unit Code / Unit</th><th>Exam No</th><th>Lecturer Name</th><th>Signature</th></tr>
<tr><td>MIC 111 - HIV/AIDS and the Society</td><td></td><td>Dr. Sibour</td><td></td></tr>
<tr><td>INS 111 - Introduction to Information Technology</td><td></td><td>Mr. Abel Mulongo</td><td></td></tr>
<tr><td>BIT 111 - Fundamentals of Programming</td><td></td><td>Towett Limo</td><td></td></tr>
<tr><td>BIT 112 - Operating Systems I</td><td></td><td>Roy Obiero</td><td></td></tr>
<tr><td>BIT 113 - Mathematics for Information Technology</td><td></td><td>Dr. Joseph Kunyoria</td><td></td></tr>
<tr><td>BIT 114 - ICT and Sustainable Development</td><td></td><td>Abel Mulongo</td><td></td></tr>
<tr><td>BIT 115 - Fundamentals of Physics</td><td></td><td>Dr. Hezekiah</td><td></td></tr>
</table>
<p style="font-size:12px;color:#555;">Carry this card + Student ID to every exam. Lecturer signs on exam day.</p>
</div>
<br>
<a class="no-print" href="#" onclick="window.print();return false;" style="background:#2563eb;color:white;padding:10px 18px;border-radius:999px;font-weight:600;text-decoration:none;display:inline-block;">Print / Download Exam Card</a>
{% endblock %}
"""
pathlib.Path("templates/accounts/pages/exam_card.html").write_text(card)
print("exam_card3 done")
