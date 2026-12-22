from django.conf import settings
from django.contrib import messages
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, PasswordResetView, PasswordResetConfirmView
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth import get_user_model
from .forms import RegistrationForm, RegistrationLoginForm
from .tokens import email_verification_token
from .models import ExamCardRequest, Unit, ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES, SupervisorProfile, SupervisorNomination

User = get_user_model()

def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = email_verification_token.make_token(user)
            verify_url = settings.SITE_URL + reverse("verify-email", kwargs={"uidb64": uid, "token": token})
            send_mail(
                "Verify your Rongo University portal account",
                f"Use this link to verify your email address: {verify_url}\nThe link is single-use and expires when the token becomes invalid.",
                settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False,
            )
            return redirect("login")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {"form": form})

def verify_email(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    if user and email_verification_token.check_token(user, token):
        user.email_verified = True
        user.is_active = True
        user.save(update_fields=["email_verified", "is_active"])
        messages.success(request, "Email verified. You can now sign in.")
        return redirect("login")
    return render(request, "accounts/verification_invalid.html", status=400)

class PortalLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = RegistrationLoginForm

    def form_valid(self, form):
        return super().form_valid(form)

@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")

class PortalPasswordResetView(PasswordResetView):
    template_name = "accounts/password_reset.html"
    email_template_name = "accounts/password_reset_email.txt"
    subject_template_name = "accounts/password_reset_subject.txt"
    success_url = "/accounts/password-reset/done/"

class PortalPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    success_url = "/accounts/password-reset/complete/"

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
def has_paid_semester_fee(user):
    return bool(getattr(user, 'fee_cleared', False))

@login_required
def exam_card(request):
    approved = ExamCardRequest.objects.filter(student=request.user, status="approved").exists()
    pending = ExamCardRequest.objects.filter(student=request.user, status="pending").exists()
    can_download = approved or has_paid_semester_fee(request.user)
    _ymap = {"First Year":"Year 1","Second Year":"Year 2","Third Year":"Year 3","Fourth Year":"Year 4","Year 1":"Year 1","Year 2":"Year 2","Year 3":"Year 3","Year 4":"Year 4"}
    _ynorm = _ymap.get(request.user.year_of_study, request.user.year_of_study)
    units = Unit.objects.filter(programme__iexact=request.user.programme, year_of_study__in=[request.user.year_of_study, _ynorm])
    return render(request, "accounts/pages/exam_card.html", {"can_download": can_download, "exam_pending": pending, "exam_approved": approved, "units": units})

@login_required
def request_exam_card(request):
        ExamCardRequest.objects.get_or_create(student=request.user, status="pending")
        return redirect("exam_card")
@login_required
def pay_fee(request): return render(request, "accounts/pages/pay_fee.html")
@login_required
def timetable(request): return render(request, 'accounts/pages/timetable.html')
@login_required
def evaluations(request): return render(request, 'accounts/pages/evaluations.html')
@login_required
def gown(request): return render(request, 'accounts/pages/gown.html')
@login_required
def rules(request): return render(request, 'accounts/pages/rules.html')
@login_required
def settings_page(request): return render(request, 'accounts/pages/settings_page.html')

@login_required
def settings_page(request):
    return render(request, "accounts/settings.html")

@login_required
def logout_view(request):
    if request.method == "POST":
        auth_logout(request)
        return redirect("login")
    return render(request, "accounts/settings.html")


@login_required
def edit_profile(request):
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = ProfileUpdateForm(instance=request.user)
    return render(request, "accounts/pages/edit_profile.html", {"form": form})


@login_required
def clearance_request(request):
    if request.method == "POST":
        ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES, SupervisorProfile, SupervisorNomination.objects.create(
            student=request.user,
            reason=request.POST.get("reason", "Graduation"),
            department=request.POST.get("department", ""),
            notes=request.POST.get("notes", ""),
        )
        return redirect("clearance_request")
    my_requests = ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, STAGES, SupervisorProfile, SupervisorNomination.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "accounts/clearance_request.html", {"my_requests": my_requests})


@login_required
def academic_requisition(request):
    if request.method == "POST":
        AcademicRequisition.objects.create(student=request.user, req_type=request.POST.get("req_type", "Transcript"), details=request.POST.get("details", ""), attachment=request.FILES.get("attachment"))
        return redirect("academic_requisition")
    my_requests = AcademicRequisition.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "accounts/academic_requisition.html", {"my_requests": my_requests})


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


@login_required
def supervisors(request):
    return render(request, "accounts/supervisors.html", {"supervisors": SupervisorProfile.objects.all().order_by("name")})

@login_required
def supervisor_detail(request, pk):
    sup = SupervisorProfile.objects.get(pk=pk)
    # students supervised by this supervisor (by name match on Thesis)
    students = Thesis.objects.filter(supervisor__icontains=sup.name)
    return render(request, "accounts/supervisor_detail.html", {"sup": sup, "students": students})


@login_required
def supervisor_nomination(request):
    if request.method == "POST":
        sup = SupervisorProfile.objects.get(pk=request.POST.get("supervisor"))
        SupervisorNomination.objects.create(student=request.user, project_title=request.POST.get("project_title",""), project_details=request.POST.get("project_details",""), supervisor=sup)
        return redirect("supervisor_nomination")
    my = SupervisorNomination.objects.filter(student=request.user).order_by("-created_at")
    return render(request, "accounts/supervisor_nomination.html", {"my": my, "supervisors": SupervisorProfile.objects.all().order_by("name")})

from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def admin_dashboard(request):
    q = request.GET.get('q','').strip()
    found = None
    if q:
        found = User.objects.filter(registration_number__icontains=q).first()
    ctx = {
        'total_students': User.objects.filter(is_staff=False).count(),
        'total_staff': User.objects.filter(is_staff=True).count(),
        'clearance_pending': ClearanceRequest.objects.filter(status='pending').count(),
        'requisition_pending': AcademicRequisition.objects.filter(status='pending').count(),
        'nomination_pending': SupervisorNomination.objects.filter(status='pending').count(),
        'supervisors_active': SupervisorProfile.objects.count(),
        'q': q, 'found': found,
    }
    if found:
        ctx['found_clearance'] = ClearanceRequest.objects.filter(student=found).order_by('-id')[:3]
        ctx['found_requisition'] = AcademicRequisition.objects.filter(student=found).order_by('-id')[:3]
        ctx['found_nomination'] = SupervisorNomination.objects.filter(student=found).order_by('-id')[:3]
    return render(request, 'accounts/admin_dashboard.html', ctx)

@staff_member_required
def bulk_approve(request):
    if request.method == 'POST':
        kind = request.POST.get('kind')
        ids = request.POST.getlist('ids')
        action = request.POST.get('action')
        Model = {'clearance': ClearanceRequest, 'requisition': AcademicRequisition, 'nomination': SupervisorNomination}.get(kind)
        if Model and ids:
            Model.objects.filter(id__in=ids).update(status=('allocated' if kind=='nomination' else 'approved') if action=='approve' else 'rejected')
        return redirect('bulk_approve')
    return render(request, 'accounts/bulk_approve.html', {
        'clearances': ClearanceRequest.objects.filter(status='pending'),
        'requisitions': AcademicRequisition.objects.filter(status='pending'),
        'nominations': SupervisorNomination.objects.filter(status='pending'),
    })

def landing(request):
    return render(request, 'accounts/landing.html')
def student_portal(request):
    if request.user.is_authenticated and not request.user.is_staff:
        return redirect('dashboard')
    return redirect('login')
def admin_portal(request):
    if request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser):
        return redirect('admin_dashboard')
    return redirect('admin_login')
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import CourseRegistration, Unit

@login_required
def course_registration(request):
    f = {}
    if getattr(request.user, "programme", None): f["programme"] = request.user.programme
    if getattr(request.user, "year_of_study", None): f["year_of_study"] = request.user.year_of_study
    if getattr(request.user, "semester", None): f["semester"] = request.user.semester
    units = Unit.objects.filter(**f).order_by("code")
    if not units.exists():
        units = Unit.objects.all().order_by("code")
    if request.method == "POST":
        unit = get_object_or_404(Unit, id=request.POST.get("unit_id"))
        reg, created = CourseRegistration.objects.get_or_create(student=request.user, unit=unit)
        if not created:
            reg.delete()
        return redirect("course_registration")
    rid = set(CourseRegistration.objects.filter(student=request.user, unit__in=units).values_list("unit_id", flat=True))
    return render(request, "accounts/course_registration.html", {"units": units, "registered_ids": rid, "total_units": len(rid), "total_credits": len(rid) * 3})
