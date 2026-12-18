import pathlib
p = pathlib.Path("accounts/views.py")
t = p.read_text()
# After successful register, go to login (signing-in) instead of registration_sent
t = t.replace(
    'return render(request, "accounts/registration_sent.html")',
    'return redirect("login")'
)
p.write_text(t)
print("FIXED REGISTER")
import py_compile
py_compile.compile(str(p), doraise=True)
print("PYTHON OK")
