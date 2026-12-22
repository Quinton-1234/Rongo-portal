import pathlib
p = pathlib.Path("templates/accounts/dashboard.html")
t = p.read_text()
t = t.replace("accounts/accounts/password-change/", "/accounts/password-change/")
p.write_text(t)
print("fixed")
