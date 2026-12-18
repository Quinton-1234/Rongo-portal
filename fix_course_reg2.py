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
rows = ""
for c,t,l in units:
    rows += '<tr><td style="border:1px solid #111;padding:8px;">' + c + '</td><td style="border:1px solid #111;padding:8px;">' + t + '</td><td style="border:1px solid #111;padding:8px;">' + l + '</td><td style="border:1px solid #111;padding:8px;">3</td><td class="st" style="border:1px solid #111;padding:8px;color:green;font-weight:600;">Registered</td><td style="border:1px solid #111;padding:8px;"><button type="button" onclick="toggle(this)" style="background:#dc2626;color:white;padding:6px 12px;border:none;border-radius:999px;font-weight:600;">Deregister</button></td></tr>'
html = "{% extends \"base.html\" %}\n{% block content %}\n<script>function toggle(btn){var r=btn.closest('tr');var s=r.querySelector('.st');if(s.textContent.trim()==='Registered'){s.textContent='Not Registered';s.style.color='#dc2626';btn.textContent='Register';btn.style.background='#166534';}else{s.textContent='Registered';s.style.color='green';btn.textContent='Deregister';btn.style.background='#dc2626';}var n=document.querySelectorAll('.st');var c=0;for(var i=0;i<n.length;i++){if(n[i].textContent.trim()==='Registered')c++;}document.getElementById('tot').textContent='Total Units Registered: '+c+' | Total Credit Hours: '+(c*3);} </script>\n<a href=\"{% url 'dashboard' %}\">Back to Dashboard</a>\n<h2>Course Registration - Semester 1, Year 1</h2>\n<p><strong>Name:</strong> {{ user.first_name }} {{ user.last_name }} | <strong>Reg No:</strong> {{ user.registration_number }}<br><strong>Programme:</strong> {{ user.programme }}</p>\n<p style=\"background:#fef3c7;padding:10px;border-radius:8px;\">Tick Register / Deregister per unit, then tap Save below.</p>\n<table style=\"border-collapse:collapse;width:100%;\"><tr><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Unit Code</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Unit Title</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Lecturer</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Credit</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Status</th><th style=\"border:1px solid #111;padding:8px;text-align:left;\">Action</th></tr>" + rows + "</table><p id=\"tot\"><strong>Total Units Registered: 7 | Total Credit Hours: 21</strong></p><button onclick=\"alert('Registration saved!');return false;\" style=\"background:#2563eb;color:white;padding:10px 18px;border:none;border-radius:999px;font-weight:600;\">Save Registration</button>\n{% endblock %}\n"
pathlib.Path("templates/accounts/course_registration.html").write_text(html)
print("course_reg2 done")
