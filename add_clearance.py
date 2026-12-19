import pathlib

# 1. MODEL - append to accounts/models.py
p = pathlib.Path("accounts/models.py")
t = p.read_text()
if "class ClearanceRequest" not in t:
    t += '''

class ClearanceRequest(models.Model):
    STATUS_CHOICES = [("pending", "Pending"), ("approved", "Approved"), ("rejected", "Rejected")]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="clearance_requests")
    reason = models.CharField(max_length=100, default="Graduation")
    department = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    requested_at = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviewed_clearances")
    def __str__(self):
        return f"{self.student} - {self.status}"
'''
    p.write_text(t)
    print("model added")

# 2. VIEW - append to accounts/views.py
p = pathlib.Path("accounts/views.py")
t = p.read_text()
if "def clearance_request" not in t:
    t = t.replace("from .models import ExamCardRequest, Unit", "from .models import ExamCardRequest, Unit, ClearanceRequest")
    if "ClearanceRequest" not in t.splitlines()[0:20].__str__():
        pass
    t += '''

@login_required
def clearance_request(request):
    if request.method == "POST":
        ClearanceRequest.objects.create(
            student=request.user,
            reason=request.POST.get("reason", "Graduation"),
            department=request.POST.get("department", ""),
            notes=request.POST.get("notes", ""),
        )
        return redirect("clearance_request")
    my_requests = ClearanceRequest.objects.filter(student=request.user).order_by("-requested_at")
    return render(request, "accounts/clearance_request.html", {"my_requests": my_requests})
'''
    p.write_text(t)
    print("view added")

# 3. URL - replace TemplateView with real view
p = pathlib.Path("accounts/urls.py")
t = p.read_text()
t = t.replace(
    'TemplateView.as_view(template_name="accounts/clearance_request.html"), name="clearance_request"',
    'views.clearance_request, name="clearance_request"'
)
# fallback if pattern differs
if "views.clearance_request" not in t:
    print("URL pattern not matched - check urls.py clearance line")
else:
    p.write_text(t)
    print("url fixed")
