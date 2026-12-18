import pathlib
rows = ""
units = [
 ("MIC 111","HIV/AIDS and the Society","Dr. Sibour","3"),
 ("INS 111","Introduction to Information Technology","Mr. Abel Mulongo","3"),
 ("BIT 111","Fundamentals of Programming","Towett Limo","3"),
 ("BIT 112","Operating Systems I","Roy Obiero","3"),
 ("BIT 113","Mathematics for Information Technology","Dr. Joseph Kunyoria","3"),
 ("BIT 114","ICT and Sustainable Development","Abel Mulongo","3"),
 ("BIT 115","Fundamentals of Physics","Dr. Hezekiah","3"),
]
for c,t,l,ch in units:
    rows += '<tr><td style="border:1px solid #111;padding:8px;">' + c + '</td><td style="border:1px solid #111;padding:8px;">' + t + '</td><td style="border:1px solid #111;padding:8px;">' + l + '</td><td style="border:1px solid #111;padding:8px;">' + ch + '</td><td style="border:1px solid #111;padding:8px;color:green;font-weight:600;">Registered</td></tr>'
html = "{% extends \"base.html\" %}\n{% block content %}\n<a href=\"{% url 'dashboard' %}\">Back to Dashboard</a>\n<h2>Course Registration - Semester 1, Year 1</h2>\n<p><strong>Name:</strong> {{ user.first_name }} {{ user.last_name }} | <strong>Reg No:</strong> {{ user.registration_number }}<br><strong>Programme:</strong> {{ user.programme }}</p>\n<table style=\"border-collapse:collapse;width:100%;\"><tr><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Unit Code</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Unit Title</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Lecturer</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Credit Hours</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Status</th></tr>" + rows + "</table><p><strong>Total Units: 7 | Total Credit Hours: 21</strong></p>\n{% endblock %}\n"
pathlib.Path("templates/accounts/course_registration.html").write_text(html)
print("course_reg fixed")
