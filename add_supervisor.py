import pathlib
# 1. MODEL
p = pathlib.Path("accounts/models.py"); t = p.read_text()
if "class SupervisorProfile" not in t:
    t += '''

class SupervisorProfile(models.Model):
    name = models.CharField(max_length=255)
    department = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    expertise = models.CharField(max_length=255, blank=True, help_text="e.g. AI, Education, Networks")
    office_hours = models.CharField(max_length=255, blank=True, help_text="e.g. Mon & Wed 10am-12pm")
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to="supervisors/", null=True, blank=True)
    def __str__(self): return self.name
'''
    p.write_text(t); print("model added")

# 2. VIEWS
p = pathlib.Path("accounts/views.py"); t = p.read_text()
if "def supervisor" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES", "ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES, SupervisorProfile")
    t += '''

@login_required
def supervisors(request):
    return render(request, "accounts/supervisors.html", {"supervisors": SupervisorProfile.objects.all().order_by("name")})

@login_required
def supervisor_detail(request, pk):
    sup = SupervisorProfile.objects.get(pk=pk)
    # students supervised by this supervisor (by name match on Thesis)
    students = Thesis.objects.filter(supervisor__icontains=sup.name)
    return render(request, "accounts/supervisor_detail.html", {"sup": sup, "students": students})
'''
    p.write_text(t); print("views added")

# 3. URLS - use clean /supervisors/ path to avoid 405 cache like thesis
p = pathlib.Path("accounts/urls.py"); t = p.read_text()
if "supervisor_detail" not in t:
    t = t.replace('name="thesis_dashboard2"', 'name="thesis_dashboard2"),\n    path("supervisors/", views.supervisors, name="supervisors"),\n    path("supervisors/<int:pk>/", views.supervisor_detail, name="supervisor_detail"')
    p.write_text(t); print("urls added")
for line in t.splitlines():
    if "supervisor" in line.lower(): print(line)

# 4. ADMIN
p = pathlib.Path("accounts/admin.py"); t = p.read_text()
if "SupervisorProfile" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage,", "ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, SupervisorProfile,")
    t += '\n@admin.register(SupervisorProfile)\nclass SupervisorProfileAdmin(admin.ModelAdmin):\n    list_display = ("name", "department", "email", "expertise", "office_hours")\n    search_fields = ("name", "department", "expertise")\n'
    p.write_text(t); print("admin added")
