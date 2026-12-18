import pathlib, re
# 1. Add fee_cleared field to CustomUser
m = pathlib.Path("accounts/models.py")
t = m.read_text()
if "fee_cleared" not in t:
    # add after registration_number or programme line - find first field in CustomUser
    t = t.replace("registration_number", "registration_number", 1)
    # insert field after class CustomUser line's first field - use generic insert
    # find "class CustomUser" and insert after next line with = models.
    lines = t.splitlines()
    out = []
    inserted = False
    for i, line in enumerate(lines):
        out.append(line)
        if not inserted and "class CustomUser" in line:
            # will insert after next models field, handled below
            pass
    # simpler: insert before "def __str__" in CustomUser or at end of class - use regex
    # Insert field right after "programme =" or "year_of_study =" if exists, else after class line
    if "year_of_study" in t:
        t = t.replace("year_of_study", "year_of_study", 1)
    # fallback: add field just before first "def " after CustomUser
    t = re.sub(r"(class CustomUser.*?)(\\n    def )", r"\\1\\n    fee_cleared = models.BooleanField(default=False, help_text='Tick when semester fee is fully paid - unlocks Exam Card')\\n\\2", t, count=1, flags=re.S)
    m.write_text(t)
    print("fee_cleared field added - CHECK models.py")
else:
    print("already has fee_cleared")

# 2. Gate = that field only
v = pathlib.Path("accounts/views.py")
vt = v.read_text()
# replace whole has_paid function with simple version
vt = re.sub(r"def has_paid_semester_fee\\(user\\):.*?\\n\\n(?=def |@|#|$)", "def has_paid_semester_fee(user):\\n    return bool(getattr(user, 'fee_cleared', False))\\n\\n", vt, flags=re.S)
v.write_text(vt)
print("gate simplified to fee_cleared")
