import pathlib
# 1. MODEL
p = pathlib.Path("accounts/models.py"); t = p.read_text()
if "class SupervisorNomination" not in t:
    t += '''

class SupervisorNomination(models.Model):
    STATUS_CHOICES = [("pending","Pending - Department Review"),("dept_approved","Department Approved - Waiting Supervisor"),("supervisor_approved","Supervisor Approved - Waiting Final Allocation"),("allocated","Allocated - Completed"),("rejected","Rejected")]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="nominations")
    project_title = models.CharField(max_length=255)
    project_details = models.TextField(blank=True)
    supervisor = models.ForeignKey("SupervisorProfile", on_delete=models.SET_NULL, null=True, related_name="nominations")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="pending")
    admin_comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # On Final Allocation, auto-set Thesis supervisor
        if self.status == "allocated" and self.supervisor:
            for th in Thesis.objects.filter(student=self.student):
                th.supervisor = self.supervisor.name; th.save()
    def __str__(self): return f"{self.student} -> {self.supervisor} - {self.status}"
'''
    p.write_text(t); print("model added")

# 2. VIEWS
p = pathlib.Path("accounts/views.py"); t = p.read_text()
if "def supervisor_nomination" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES, SupervisorProfile", "ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES, SupervisorProfile, SupervisorNomination")
    t += '''

@login_required
def supervisor_nomination(request):
    if request.method == "POST":
        sup = SupervisorProfile.objects.get(pk=request.POST.get("supervisor"))
        SupervisorNomination.objects.create(student=request.user, project_title=request.POST.get("project_title",""), project_details=request.POST.get("project_details",""), supervisor=sup)
        return redirect("supervisor_nomination")
    my = SupervisorNomination.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "accounts/supervisor_nomination.html", {"my": my, "supervisors": SupervisorProfile.objects.all().order_by("name")})
'''
    p.write_text(t); print("view added")

# 3. URLS - clean path like thesis to avoid 405
p = pathlib.Path("accounts/urls.py"); t = p.read_text()
if "supervisor_nomination" not in t:
    t = t.replace('name="supervisor_detail"', 'name="supervisor_detail"),\n    path("supervisor-nomination/", views.supervisor_nomination, name="supervisor_nomination"')
    p.write_text(t); print("url added")
for l in t.splitlines():
    if "nomination" in l.lower(): print(l)

# 4. ADMIN - Department can step through statuses
p = pathlib.Path("accounts/admin.py"); t = p.read_text()
if "SupervisorNomination" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, SupervisorProfile,", "ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, SupervisorProfile, SupervisorNomination,")
    t += '\n@admin.register(SupervisorNomination)\nclass SupervisorNominationAdmin(admin.ModelAdmin):\n    list_display = ("student", "project_title", "supervisor", "status", "created_at")\n    list_filter = ("status", "supervisor")\n    search_fields = ("student__username", "project_title")\n'
    p.write_text(t); print("admin added")
