import pathlib
# 1. MODELS
p = pathlib.Path("accounts/models.py"); t = p.read_text()
if "class Thesis" not in t:
    t += '''

STAGES = ["Proposal","Chapter 1","Chapter 2","Chapter 3","Chapter 4","Chapter 5","Defense"]
class Thesis(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="theses")
    title = models.CharField(max_length=255, blank=True)
    supervisor = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    @property
    def progress(self):
        total = self.stages.count()
        if not total: return 0
        done = self.stages.filter(status="completed").count()
        return int(done * 100 / total)
    def __str__(self): return f"{self.student} - {self.title or 'Thesis'}"

class ThesisStage(models.Model):
    STATUS_CHOICES = [("not_started","Not Started"),("in_progress","In Progress"),("completed","Completed")]
    thesis = models.ForeignKey(Thesis, on_delete=models.CASCADE, related_name="stages")
    name = models.CharField(max_length=100)
    order = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="not_started")
    file = models.FileField(upload_to="thesis/", null=True, blank=True)
    comment = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: ordering = ["order"]
'''
    p.write_text(t); print("models added")

# 2. VIEWS
p = pathlib.Path("accounts/views.py"); t = p.read_text()
if "def thesis_dashboard" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition, Payment", "ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES")
    t += '''

@login_required
def thesis_dashboard(request):
    thesis = Thesis.objects.filter(student=request.user).first()
    if request.method == "POST" and not thesis:
        thesis = Thesis.objects.create(student=request.user, title=request.POST.get("title",""), supervisor=request.POST.get("supervisor",""))
        for i, s in enumerate(STAGES):
            ThesisStage.objects.create(thesis=thesis, name=s, order=i)
        return redirect("thesis_dashboard")
    if request.method == "POST" and thesis and "stage_id" in request.POST:
        st = ThesisStage.objects.get(pk=request.POST.get("stage_id"), thesis=thesis)
        if request.FILES.get("file"): st.file = request.FILES.get("file")
        if request.POST.get("status"): st.status = request.POST.get("status")
        st.save(); return redirect("thesis_dashboard")
    return render(request, "accounts/thesis_dashboard.html", {"thesis": thesis})
'''
    p.write_text(t); print("view added")

# 3. URLS
p = pathlib.Path("accounts/urls.py"); t = p.read_text()
if "thesis" not in t.lower():
    # find a line to insert after receipts
    t = t.replace('name="receipt_detail"', 'name="receipt_detail"),\n    path("thesis-dashboard/", views.thesis_dashboard, name="thesis_dashboard"')
    p.write_text(t); print("url added - CHECK")
else:
    print("thesis url already exists - check it points to views.thesis_dashboard")
    for line in t.splitlines():
        if "thesis" in line.lower(): print(line)

# 4. ADMIN
p = pathlib.Path("accounts/admin.py"); t = p.read_text()
if "Thesis" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition, Payment,", "ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage,")
    t += '\n@admin.register(Thesis)\nclass ThesisAdmin(admin.ModelAdmin):\n    list_display = ("student", "title", "supervisor", "progress", "created_at")\n@admin.register(ThesisStage)\nclass ThesisStageAdmin(admin.ModelAdmin):\n    list_display = ("thesis", "name", "status", "updated_at")\n    list_filter = ("status", "name")\n'
    p.write_text(t); print("admin added")
