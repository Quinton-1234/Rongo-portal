import pathlib
# 1. Model - add attachment + admin comment
p = pathlib.Path("accounts/models.py")
t = p.read_text()
if "attachment" not in t.split("class AcademicRequisition")[1].split("class ")[0]:
    t = t.replace(
        "    details = models.TextField(blank=True)\n    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=\"pending\")\n    requested_at = models.DateTimeField(auto_now_add=True)\n    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name=\"reviewed_requisitions\")",
        "    details = models.TextField(blank=True)\n    attachment = models.FileField(upload_to=\"requisitions/\", null=True, blank=True)\n    admin_comment = models.TextField(blank=True, help_text=\"Reason for rejection / notes from Registry\")\n    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=\"pending\")\n    requested_at = models.DateTimeField(auto_now_add=True)\n    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name=\"reviewed_requisitions\")"
    )
    p.write_text(t)
    print("model updated")

# 2. View - accept FILES
p = pathlib.Path("accounts/views.py")
t = p.read_text()
t = t.replace(
    "details=request.POST.get(\"details\", \"\"),",
    "details=request.POST.get(\"details\", \"\"),\n            attachment=request.FILES.get(\"attachment\"),"
)
p.write_text(t)
print("view updated")
