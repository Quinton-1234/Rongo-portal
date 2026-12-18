import pathlib
units = [
 ("MIC 111","HIV/AIDS and the Society","Dr. Sibour"),
 ("INS 111","Introduction to Information Technology","Mr. Abel Mulongo"),
 ("BIT 111","Fundamentals of Programming","Towett Limo"),
 ("BIT 112","Operating Systems I","Roy Obiero"),
 ("BIT 113","Mathematics for Information Technology","Dr. Joseph Kunyoria"),
 ("BIT 114","ICT and Sustainable Development","Abel Mulongo"),
 ("BIT 115","Fundamentals of Physics","Dr. Hezekiah"),
]
base = "{% extends \"base.html\" %}\n{% block content %}\n<a href=\"{% url 'dashboard' %}\">Back to Dashboard</a>\n"
UN = "{{ user.first_name }} {{ user.last_name }} | {{ user.registration_number }}"
# Evaluations
rows = ""
for c,t,l in units:
    rows += '<div style="border:1px solid #ddd;border-radius:12px;padding:14px;margin:10px 0;"><strong>' + c + ' - ' + t + '</strong><br><small>Lecturer: ' + l + '</small><br><label>Rating: <select><option>5 - Excellent</option><option>4 - Very Good</option><option>3 - Good</option><option>2 - Fair</option><option>1 - Poor</option></select></label><br><input placeholder="Comment (optional)" style="width:100%;padding:8px;margin-top:6px;border:1px solid #ddd;border-radius:8px;"></div>'
pathlib.Path("templates/accounts/pages/evaluations.html").write_text(base + "<h1>Course Evaluations</h1><p><strong>" + UN + "</strong> - Rate your 7 units</p>" + rows + "<button onclick=\"alert('Thank you! Evaluations submitted.');return false;\" style=\"background:#2563eb;color:white;padding:10px 18px;border:none;border-radius:999px;font-weight:600;\">Submit Evaluations</button>\n{% endblock %}\n")
# Registration
rows2 = ""
for c,t,l in units:
    rows2 += '<tr><td style="border:1px solid #111;padding:8px;"><input type="checkbox" checked> ' + c + '</td><td style="border:1px solid #111;padding:8px;">' + t + '</td><td style="border:1px solid #111;padding:8px;">' + l + '</td><td style="border:1px solid #111;padding:8px;color:green;font-weight:600;">Registered</td></tr>'
pathlib.Path("templates/accounts/pages/unit_registration.html").write_text(base + "<h1>Unit Registration</h1><p><strong>Programme:</strong> {{ user.programme }} | <strong>Year:</strong> {{ user.year_of_study }} | <strong>Semester:</strong> Sem 1, 2025/2026</p><table style=\"border-collapse:collapse;width:100%;\"><tr><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Unit Code</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Unit</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Lecturer</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Status</th></tr>" + rows2 + "</table><p><strong>Total: 7 units registered</strong></p>\n{% endblock %}\n")
# Timetable
tt = [("Mon","08:00-10:00","BIT 111 - Fundamentals of Programming","Towett Limo","LH 1"),("Mon","10:00-12:00","BIT 113 - Mathematics for IT","Dr. Joseph Kunyoria","LH 2"),("Tue","08:00-10:00","INS 111 - Intro to IT","Mr. Abel Mulongo","Lab 1"),("Tue","10:00-12:00","BIT 112 - Operating Systems I","Roy Obiero","Lab 1"),("Wed","08:00-10:00","MIC 111 - HIV/AIDS and Society","Dr. Sibour","LH 1"),("Wed","10:00-12:00","BIT 115 - Fundamentals of Physics","Dr. Hezekiah","LH 3"),("Thu","08:00-10:00","BIT 114 - ICT and Sustainable Dev.","Abel Mulongo","LH 1"),("Thu","10:00-12:00","BIT 111 - Fundamentals of Programming (Lab)","Towett Limo","Lab 1")]
rows3 = ""
for d,t2,u,l,v in tt:
    rows3 += '<tr><td style="border:1px solid #111;padding:8px;">' + d + '</td><td style="border:1px solid #111;padding:8px;">' + t2 + '</td><td style="border:1px solid #111;padding:8px;">' + u + '</td><td style="border:1px solid #111;padding:8px;">' + l + '</td><td style="border:1px solid #111;padding:8px;">' + v + '</td></tr>'
pathlib.Path("templates/accounts/pages/timetable.html").write_text(base + "<h1>Timetable</h1><p>BSc IT - Year 1, Sem 1</p><table style=\"border-collapse:collapse;width:100%;\"><tr><th style=\"border:1px solid #111;padding:8px;\">Day</th><th style=\"border:1px solid #111;padding:8px;\">Time</th><th style=\"border:1px solid #111;padding:8px;\">Unit</th><th style=\"border:1px solid #111;padding:8px;\">Lecturer</th><th style=\"border:1px solid #111;padding:8px;\">Venue</th></tr>" + rows3 + "</table><p style=\"font-size:12px;color:#555;\">Example times - send me your real timetable and I will correct day/time/venue.</p>\n{% endblock %}\n")
print("units3b done")
