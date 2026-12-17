import pathlib
proj = pathlib.Path.cwd()
for p in proj.rglob("*.html"):
    t = p.read_text()
    if "9700" in t:
        t = t.replace("|default:\"BIT/9700/26\"", "|default:'Not Set - Update in Settings'")
        t = t.replace("|default:'BIT/9700/26'", "|default:'Not Set - Update in Settings'")
        t = t.replace("BIT/9700/26", "Not Set")
        p.write_text(t)
        print("FIXED", p)
print("DONE")
