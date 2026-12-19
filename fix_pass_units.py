import pathlib
p = pathlib.Path("accounts/views.py")
t = p.read_text()
t = t.replace('"exam_approved": approved', '"exam_approved": approved, "units": units')
p.write_text(t)
print("done")
