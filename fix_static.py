import pathlib
p = list(pathlib.Path.cwd().rglob("settings.py"))[0]
t = p.read_text()
if "STATIC_ROOT" not in t:
    # add after STATIC_URL line
    t = t.replace('STATIC_URL', 'STATIC_ROOT = BASE_DIR / "staticfiles"\nSTATIC_URL')
    p.write_text(t)
    print("STATIC_ROOT ADDED in", p)
else:
    print("STATIC_ROOT already exists")
print("DONE")
