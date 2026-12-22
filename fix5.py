import pathlib
p = pathlib.Path("templates/accounts/services_dashboard.html")
t = p.read_text()
t = t.replace('href="accounts/password-change/"', 'href="/accounts/password-change/"')
t = t.replace("href='accounts/password-change/'", "href='/accounts/password-change/'")
p.write_text(t)
print("fixed")
