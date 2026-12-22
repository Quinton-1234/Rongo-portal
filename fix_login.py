import pathlib
p = pathlib.Path("templates/accounts/login.html")
t = p.read_text()
t = t.replace('<a href="#">Forgot Password?</a>', '<a href="/accounts/password-reset/">Forgot Password?</a>')
t = t.replace('<a href="#">Create an account</a>', '<a href="/accounts/register/">Create an account</a>')
p.write_text(t)
print("fixed login links")
