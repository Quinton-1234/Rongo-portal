import pathlib
html = """{% extends "base.html" %}
{% block content %}
<style id="card-style">
@media print { .no-print { display:none !important; } }
.card { max-width:720px; background:white; border:2px solid #111; border-radius:14px; overflow:hidden; font-family:Arial,sans-serif; }
.card-head { background:#166534; color:white; text-align:center; padding:16px; }
.card-head h2 { margin:0; font-size:22px; letter-spacing:1px; }
.card-head p { margin:4px 0 0; font-size:13px; }
table.info-tbl, table.units, table.sign-tbl { width:100%; border-collapse:collapse; }
table.info-tbl td { border:none; padding:10px; vertical-align:top; font-size:14px; }
.label { color:#555; font-size:12px; }
table.units th { background:#166534; color:white; padding:9px; font-size:13px; text-align:left; }
table.units td { border:1px solid #ccc; padding:9px; font-size:13px; }
table.units tr:nth-child(even) td { background:#f8fafc; }
table.sign-tbl td { border:none; text-align:center; font-size:12px; padding:16px 10px 14px; }
.sign-line { border-top:1px solid #111; margin-top:40px; padding-top:4px; }
</style>
<a class="no-print" href="{% url 'dashboard' %}">Back to Dashboard</a>
<h1 class="no-print">Exam Card</h1>
{% if can_download %}
<div class="card" id="card">
<div class="card-head"><h2>RONGO UNIVERSITY</h2><p>EXAMINATION CARD &nbsp;|&nbsp; Semester 1, 2025/2026 &nbsp;|&nbsp; Status: Cleared</p></div>
<table class="info-tbl"><tr>
<td style="width:110px;">{% if user.profile_picture %}<img src="{{ user.profile_picture.url }}" style="width:100px;height:110px;object-fit:cover;border:1px solid #ddd;border-radius:8px;">{% else %}<div style="width:100px;height:110px;background:#eee;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:28px;">EL</div>{% endif %}</td>
<td><p><span class="label">FULL NAME</span><br><strong>{{ user.first_name }} {{ user.last_name }}</strong></p><p><span class="label">REG NUMBER</span><br><strong>{{ user.registration_number }}</strong></p></td>
<td><p><span class="label">PROGRAMME</span><br><strong>{{ user.programme }}</strong></p><p><span class="label">YEAR / SEMESTER</span><br><strong>{{ user.year_of_study }} &nbsp;|&nbsp; Semester 1</strong></p></td>
</tr></table>
<table class="units">
<tr><th style="width:6%;">#</th><th style="width:16%;">Unit Code</th><th>Unit Title</th><th>Lecturer</th><th style="width:12%;">Exam No</th><th style="width:14%;">Signature</th></tr>
<tr><td>1</td><td>MIC 111</td><td>HIV/AIDS and the Society</td><td>Dr. Sibour</td><td></td><td></td></tr>
<tr><td>2</td><td>INS 111</td><td>Introduction to Information Technology</td><td>Mr. Abel Mulongo</td><td></td><td></td></tr>
<tr><td>3</td><td>BIT 111</td><td>Fundamentals of Programming</td><td>Towett Limo</td><td></td><td></td></tr>
<tr><td>4</td><td>BIT 112</td><td>Operating Systems I</td><td>Roy Obiero</td><td></td><td></td></tr>
<tr><td>5</td><td>BIT 113</td><td>Mathematics for Information Technology</td><td>Dr. Joseph Kunyoria</td><td></td><td></td></tr>
<tr><td>6</td><td>BIT 114</td><td>ICT and Sustainable Development</td><td>Abel Mulongo</td><td></td><td></td></tr>
<tr><td>7</td><td>BIT 115</td><td>Fundamentals of Physics</td><td>Dr. Hezekiah</td><td></td><td></td></tr>
</table>
<table class="sign-tbl"><tr><td><div class="sign-line">Student Signature</div></td><td><div class="sign-line">HOD Signature</div></td><td><div class="sign-line">Registrar Signature</div></td></tr></table>
<p style="text-align:center;font-size:12px;color:#555;padding:0 16px 14px;">Carry this card + Student ID to every exam. No card, no exam.</p>
</div>
<br>
<button type="button" class="no-print" onclick="printCard()" style="background:#2563eb;color:white;padding:10px 18px;border:none;border-radius:999px;font-weight:600;">Print / Download Exam Card</button>
<script>function printCard(){var c=document.getElementById("card").outerHTML;var css=document.getElementById("card-style").innerHTML;var w=window.open("","_blank");w.document.write("<html><head><title>Exam Card</title><style>"+css+"body{margin:0;font-family:Arial,sans-serif;}</style></head><body>"+c+"</body></html>");w.document.close();w.focus();setTimeout(function(){w.print();},500);}</script>
{% else %}
<div style="max-width:720px;background:#fef2f2;border:2px solid #ef4444;border-radius:14px;padding:24px;text-align:center;">
<h2 style="color:#b91c1c;margin:0;">Exam Card Blocked</h2>
<p style="font-size:15px;">You have not cleared your Semester Fee for this semester.</p>
<p>Pay your semester fee to unlock and download your Exam Card.</p>
<a href="/pay-fee/" style="display:inline-block;background:#16a34a;color:white;padding:12px 22px;border-radius:999px;text-decoration:none;font-weight:700;">Pay Semester Fee</a>
</div>
{% endif %}
{% endblock %}
"""
pathlib.Path("templates/accounts/pages/exam_card.html").write_text(html)
print("clean gated card done")
