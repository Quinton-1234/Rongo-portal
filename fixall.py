import pathlib
for p in pathlib.Path("templates").rglob("*.html"):
    t = p.read_text(errors="ignore")
    orig = t
    t = t.replace("accounts/accounts/password_change/", "accounts/password-change/")
    t = t.replace("accounts/accounts/password-change/", "accounts/password-change/")
    t = t.replace("accounts/password_change/", "accounts/password-change/")
    t = t.replace('href="accounts/password-change/"', 'href="/accounts/password-change/"')
    if t != orig:
        p.write_text(t)
        print("fixed", p)
