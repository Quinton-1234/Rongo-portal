import pathlib, re
# MODEL - with attachment + admin_comment included
p = pathlib.Path("accounts/models.py")
t = p.read_text()
if "class AcademicRequisition" not in t:
    t += '''

class AcademicRequisition(models.Model):
    STATUS_CHOICES = [("pending", "Pending"), ("approved", "Approved"), ("rejected", "Rejected")]
    TYPE_CHOICES = [("Transcript", "Transcript"), ("Recommendation Letter", "Recommendation Letter"), ("Confirmation Letter", "Confirmation Letter"), ("Other", "Other")]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="requisitions")
    req_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default="Transcript")
    details = models.TextField(blank=True)
    attachment = models.FileField(upload_to="requisitions/", null=True, blank=True)
    admin_comment = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    requested_at = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviewed_requisitions")
    def __str__(self):
        return f"{self.student} - {self.req_type} - {self.status}"
'''
    p.write_text(t)
    print("model added")
else:
    print("model already exists")

# VIEW
p = pathlib.Path("accounts/views.py")
t = p.read_text()
if "def academic_requisition" not in t:
    t = t.replace("ClearanceRequest", "ClearanceRequest, AcademicRequisition")
    t += '''

@login_required
def academic_requisition(request):
    if request.method == "POST":
        AcademicRequisition.objects.create(student=request.user, req_type=request.POST.get("req_type", "Transcript"), details=request.POST.get("details", ""), attachment=request.FILES.get("attachment"))
        return redirect("academic_requisition")
    my_requests = AcademicRequisition.objects.filter(student=request.user).order_by("-requested_at")
    return render(request, "accounts/academic_requisition.html", {"my_requests": my_requests})
'''
    p.write_text(t)
    print("view added")

# URL
p = pathlib.Path("accounts/urls.py")
t = p.read_text()
for line in t.splitlines():
    if "requisition" in line.lower(): print("URL line:", line)
t2 = re.sub(r'path\\("([^"]*requisition[^"]*)",\\s*TemplateView\\.as_view\\(template_name="[^"]+"\\),\\s*name="([^"]+)"\\)', r'path("\\1", views.academic_requisition, name="\\2")', t)
if t2 != t:
    p.write_text(t2); print("url fixed")
else:
    print("URL NOT auto-fixed - paste the URL line above")

# ADMIN
p = pathlib.Path("accounts/admin.py")
t = p.read_text()
if "AcademicRequisition" not in t:
    t = t.replace("ClearanceRequest,", "ClearanceRequest, AcademicRequisition,")
    t += '\n@admin.register(AcademicRequisition)\nclass AcademicRequisitionAdmin(admin.ModelAdmin):\n    list_display = ("student", "req_type", "status", "requested_at")\n    list_filter = ("status", "req_type")\n    search_fields = ("student__username", "student__registration_number")\n'
    p.write_text(t); print("admin added")
