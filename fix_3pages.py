import pathlib
proj = pathlib.Path.cwd()
found = list(proj.rglob("course_registration.html"))
tmpl = found[0].parent if found else proj/"accounts"/"templates"/"accounts"
print("TMPL:", tmpl)

# 1. COURSE REGISTRATION
(tmpl/"course_registration.html").write_text("""{% extends "base.html" %}
{% block content %}
<h2>📚 Course Registration - Semester 1, Year 1</h2>
<p><b>Name:</b> {{ user.first_name|default:"Emmanuel Laiser" }} | <b>Reg:</b> BIT/9700/26 | <b>Programme:</b> BIT</p>
<form onsubmit="alert('Registration submitted!');return false;">
<table border="1" cellpadding="8" cellspacing="0" style="border-collapse:collapse;width:100%">
<tr><th>Select</th><th>Code</th><th>Unit Name</th><th>Credit Hours</th></tr>
<tr><td><input type="checkbox" checked></td><td>BIT 1101</td><td>Introduction to Computing</td><td>3</td></tr>
<tr><td><input type="checkbox" checked></td><td>BIT 1102</td><td>Communication Skills</td><td>3</td></tr>
<tr><td><input type="checkbox" checked></td><td>BIT 1103</td><td>Mathematics for IT</td><td>3</td></tr>
<tr><td><input type="checkbox" checked></td><td>BIT 1104</td><td>Computer Organisation</td><td>3</td></tr>
<tr><td><input type="checkbox" checked></td><td>BIT 1105</td><td>Programming Fundamentals</td><td>3</td></tr>
<tr><td><input type="checkbox" checked></td><td>BIT 1106</td><td>Database Systems I</td><td>3</td></tr>
</table>
<p><b>Total Units:</b> 6 | <b>Total Credit Hours:</b> 18</p>
<button type="submit" style="background:#16a34a;color:white;padding:10px 20px;border:none;border-radius:8px;font-size:16px">✅ Submit Registration</button>
<a href="{% url 'dashboard' %}" style="margin-left:12px">Back to Dashboard</a>
</form>
{% endblock %}
""")

# 2. FEE STATEMENT
(tmpl/"fee_statement.html").write_text("""{% extends "base.html" %}
{% block content %}
<h2>🧾 Fee Statement</h2>
<p><b>Name:</b> Emmanuel Laiser | <b>Reg:</b> BIT/9700/26 | <b>Programme:</b> BIT | <b>Year:</b> Year 1</p>
<table border="1" cellpadding="8" cellspacing="0" style="border-collapse:collapse;width:100%">
<tr><th>Semester</th><th>Expected (KES)</th><th>Paid (KES)</th><th>Balance (KES)</th></tr>
<tr><td>Year 1 Semester 1</td><td>95,000</td><td>0</td><td>95,000</td></tr>
<tr><td>Year 1 Semester 2</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td><b>TOTAL</b></td><td><b>95,000</b></td><td><b>0</b></td><td><b>95,000</b></td></tr>
</table>
<p style="color:#dc2626"><b>Outstanding Balance: KES 95,000</b></p>
<a href="{% url 'pay_fee' %}" style="background:#16a34a;color:white;padding:10px 20px;border-radius:8px;text-decoration:none">💳 Pay Fee Now</a>
<a href="{% url 'dashboard' %}" style="margin-left:12px">Back to Dashboard</a>
<br><br><button onclick="window.print()">🖨️ Print Statement</button>
{% endblock %}
""")

# 3. TRANSCRIPT
(tmpl/"transcript.html").write_text("""{% extends "base.html" %}
{% block content %}
<h2>📜 Transcript - Provisional</h2>
<p><b>Name:</b> Emmanuel Laiser | <b>Reg:</b> BIT/9700/26 | <b>Programme:</b> Bachelor of Information Technology</p>
<h3>Year 1 Semester 1</h3>
<table border="1" cellpadding="8" cellspacing="0" style="border-collapse:collapse;width:100%">
<tr><th>Code</th><th>Unit</th><th>Grade</th><th>Points</th></tr>
<tr><td>BIT 1101</td><td>Introduction to Computing</td><td>A</td><td>12</td></tr>
<tr><td>BIT 1102</td><td>Communication Skills</td><td>B+</td><td>11</td></tr>
<tr><td>BIT 1103</td><td>Mathematics for IT</td><td>B</td><td>10</td></tr>
<tr><td>BIT 1104</td><td>Computer Organisation</td><td>A-</td><td>11</td></tr>
<tr><td>BIT 1105</td><td>Programming Fundamentals</td><td>A</td><td>12</td></tr>
<tr><td>BIT 1106</td><td>Database Systems I</td><td>B+</td><td>11</td></tr>
</table>
<p><b>GPA:</b> 3.72 | <b>Classification:</b> Second Class Upper</p>
<button onclick="window.print()">🖨️ Print Transcript</button>
<a href="{% url 'dashboard' %}" style="margin-left:12px">Back to Dashboard</a>
{% endblock %}
""")
print("DONE - 3 pages built")
