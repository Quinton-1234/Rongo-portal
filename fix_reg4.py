import pathlib
proj = pathlib.Path.cwd()
for p in proj.rglob("*.html"):
    t = p.read_text()
    orig = t
    t = t.replace("{{ user.username }}", "{{ user.registration_number }}")
    t = t.replace("{{ user.profile.registration_number }}", "{{ user.registration_number }}")
    t = t.replace("{{ user.profile.programme }}", "{{ user.programme }}")
    t = t.replace("{{ user.profile.year_of_study }}", "{{ user.year_of_study }}")
    t = t.replace("{{ user.profile.date_of_birth }}", "{{ user.date_of_birth }}")
    t = t.replace("{{ user.profile.gender }}", "{{ user.gender }}")
    t = t.replace("{{ user.profile.campus }}", "{{ user.campus }}")
    t = t.replace("{{ user.profile.phone }}", "{{ user.phone }}")
    if t != orig:
        p.write_text(t)
        print("FIXED", p)
print("DONE")
