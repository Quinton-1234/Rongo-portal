import pathlib
for p in pathlib.Path("templates").rglob("*.html"):
    lines = p.read_text(errors="ignore").splitlines()
    new = [l for l in lines if "password-change" not in l and "password_change" not in l]
    if len(new) != len(lines):
        p.write_text("\n".join(new) + "\n")
        print("cleaned", p)
