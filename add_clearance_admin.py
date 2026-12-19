import pathlib
p = pathlib.Path("accounts/admin.py")
t = p.read_text()
print("---imports---")
print("\n".join([l for l in t.splitlines() if "import" in l][:10]))
if "ClearanceRequest" not in t:
    # add to model import
    t = t.replace("from .models import", "from .models import ClearanceRequest,")
    # if that made duplicate, clean: handle common case where import is multiline
    if "ClearanceRequest, ClearanceRequest" in t:
        t = t.replace("ClearanceRequest, ClearanceRequest", "ClearanceRequest")
    t += '''

@admin.register(ClearanceRequest)
class ClearanceRequestAdmin(admin.ModelAdmin):
    list_display = ("student", "reason", "department", "status", "requested_at")
    list_filter = ("status", "reason")
    search_fields = ("student__username", "student__registration_number", "student__first_name")
'''
    p.write_text(t)
    print("admin added")
else:
    print("already in admin")
