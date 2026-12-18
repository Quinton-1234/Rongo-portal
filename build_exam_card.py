import pathlib
card = """{% extends "base.html" %}
{% block content %}
<a href="{% url 'dashboard' %}">Back to Dashboard</a>
<h1>Exam Card</h1>
<div style="border:2px solid #111;border-radius:12px;padding:20px;max-width:480px;background:white;">
<p><strong>RONGO UNIVERSITY</strong><br><small>EXAMINATION CARD</small></p>
<hr>
{% if user.profile_picture %}<img src="{{ user.profile_picture.url }}" style="width:90px;height:90px;object-fit:cover;border-radius:8px;">{% endif %}
<p><strong>Name:</strong> {{ user.first_name }} {{ user.last_name }}</p>
<p><strong>Reg No:</strong> {{ user.registration_number }}</p>
<p><strong>Programme:</strong> {{ user.programme }}</p>
<p><strong>Year:</strong> {{ user.year_of_study }}</p>
<p><strong>Semester:</strong> Semester 1 - 2025/2026</p>
<p style="font-size:12px;color:#555;">Carry this card + Student ID to every exam. No card, no exam.</p>
</div>
<br>
<button onclick="window.print()" style="background:#2563eb;color:white;padding:10px 18px;border:none;border-radius:999px;font-weight:600;">Print / Download Exam Card</button>
{% endblock %}
"""
pathlib.Path("templates/accounts/pages/exam_card.html").write_text(card)
print("exam_card.html done")
