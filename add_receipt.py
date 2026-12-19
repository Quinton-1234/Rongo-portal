import pathlib, re
# 1. MODEL
p = pathlib.Path("accounts/models.py")
t = p.read_text()
if "class Payment" not in t:
    t += '''

class Payment(models.Model):
    STATUS_CHOICES = [("pending", "Pending Verification"), ("verified", "Verified"), ("rejected", "Rejected")]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=50, default="M-Pesa")
    reference = models.CharField(max_length=100, blank=True, help_text="M-Pesa code / Bank slip no")
    proof = models.FileField(upload_to="payment_proofs/", null=True, blank=True)
    receipt_number = models.CharField(max_length=50, blank=True, unique=True)
    admin_comment = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(null=True, blank=True)
    def save(self, *args, **kwargs):
        if self.status == "verified" and not self.receipt_number:
            import uuid
            self.receipt_number = f"RCPT-{uuid.uuid4().hex[:8].upper()}"
            from django.utils import timezone
            self.verified_at = timezone.now()
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.student} - {self.amount} - {self.status}"
'''
    p.write_text(t); print("model added")

# 2. VIEWS - receipts list + receipt detail
p = pathlib.Path("accounts/views.py")
t = p.read_text()
if "def receipts" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition", "ClearanceRequest, AcademicRequisition, Payment")
    t += '''

@login_required
def receipts(request):
    if request.method == "POST":
        Payment.objects.create(student=request.user, amount=request.POST.get("amount") or 0, method=request.POST.get("method", "M-Pesa"), reference=request.POST.get("reference", ""), proof=request.FILES.get("proof"))
        return redirect("receipts")
    my_payments = Payment.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "accounts/receipts.html", {"my_payments": my_payments})

@login_required
def receipt_detail(request, pk):
    pay = Payment.objects.get(pk=pk, student=request.user)
    return render(request, "accounts/receipt_detail.html", {"pay": pay})
'''
    p.write_text(t); print("views added")

# 3. URLS
p = pathlib.Path("accounts/urls.py")
t = p.read_text()
for line in t.splitlines():
    if "receipt" in line.lower(): print("URL line:", line)
# replace TemplateView for receipts
t2 = t.replace('TemplateView.as_view(template_name="accounts/receipts.html"), name="receipts"', 'views.receipts, name="receipts"')
if t2 != t:
    p.write_text(t2); print("receipts url fixed")
# add detail url if not present
t = pathlib.Path("accounts/urls.py").read_text()
if "receipt_detail" not in t:
    t = t.replace('name="receipts"', 'name="receipts"),\n    path("receipts/<int:pk>/", views.receipt_detail, name="receipt_detail"')
    pathlib.Path("accounts/urls.py").write_text(t); print("detail url added")

# 4. ADMIN
p = pathlib.Path("accounts/admin.py")
t = p.read_text()
if "Payment" not in t:
    t = t.replace("ClearanceRequest, AcademicRequisition,", "ClearanceRequest, AcademicRequisition, Payment,")
    t += '\n@admin.register(Payment)\nclass PaymentAdmin(admin.ModelAdmin):\n    list_display = ("student", "amount", "method", "reference", "status", "receipt_number", "created_at")\n    list_filter = ("status", "method")\n    search_fields = ("student__username", "student__registration_number", "reference", "receipt_number")\n'
    p.write_text(t); print("admin added")
