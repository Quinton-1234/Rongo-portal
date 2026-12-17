import pathlib
proj = pathlib.Path.cwd()
tmpl = list(proj.rglob("transcript.html"))[0].parent
for fname in ["transcript.html","fee_statement.html"]:
    p = tmpl/fname
    t = p.read_text()
    t = t.replace("Emmanuel Laiser", "{{ user.first_name|default:user.username }} {{ user.last_name|default:'' }}")
    t = t.replace("BIT/9700/26", "{{ user.profile.registration_number|default:'BIT/9700/26' }}")
    p.write_text(t)
    print("FIXED", fname)
