from django.conf import settings
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

class PortalUserManager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("An institutional email address is required.")
        email = self.normalize_email(email).lower()
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        return self._create_user(email, password, **extra_fields)

class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    registration_number = models.CharField(max_length=40, unique=True)
    programme = models.CharField(max_length=180)
    year_of_study = models.CharField(max_length=30)
    email_verified = models.BooleanField(default=False)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True, choices=[("Male","Male"),("Female","Female"),("Other","Other")])
    campus = models.CharField(max_length=100, blank=True, default="Rongo University - Main Campus")
    phone = models.CharField(max_length=30, blank=True)
    profile_picture = models.FileField(upload_to="profile_pics/", null=True, blank=True)
    fee_cleared = models.BooleanField(default=False)
    role = models.CharField(
        max_length=20,
        choices=[("student", "Student"), ("lecturer", "Lecturer"), ("admin", "Administrator")],
        default="student",
    )

    objects = PortalUserManager()
    USERNAME_FIELD = "registration_number"
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.registration_number


class ExamCardRequest(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exam_card_requests")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    requested_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviewed_exam_cards")
    def __str__(self):
        return f"{self.student} - {self.status}"


class Unit(models.Model):
    programme = models.CharField(max_length=180)
    year_of_study = models.CharField(max_length=30)
    semester = models.CharField(max_length=30, default="Semester 1")
    code = models.CharField(max_length=20)
    title = models.CharField(max_length=200)
    lecturer = models.CharField(max_length=100, blank=True)
    class Meta:
        ordering = ["code"]
    def __str__(self):
        return f"{self.code} - {self.title}"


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


class SupervisorProfile(models.Model):
    name = models.CharField(max_length=255)
    department = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    expertise = models.CharField(max_length=255, blank=True, help_text="e.g. AI, Education, Networks")
    office_hours = models.CharField(max_length=255, blank=True, help_text="e.g. Mon & Wed 10am-12pm")
    bio = models.TextField(blank=True)
    photo = models.FileField(upload_to="supervisors/", null=True, blank=True)
    def __str__(self): return self.name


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

class CourseRegistration(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="course_registrations")
    unit = models.ForeignKey("Unit", on_delete=models.CASCADE, related_name="registrations")
    registered_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ("student", "unit")
        ordering = ["unit__code"]
    def __str__(self):
        return f"{self.student} - {self.unit.code}"
