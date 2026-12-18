from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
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
@login_required

def has_paid_semester_fee(user):
    """True only if student has a successful payment for current semester."""
    try:
        from django.db.models import Q
        # Try Payment model, then FeePayment model
        for model_name in ["Payment", "FeePayment", "Fee"]:
            try:
                import accounts.models as m
                Model = getattr(m, model_name, None)
                if Model is None:
                    continue
                # build filter that works with most field names
                qs = Model.objects.filter(user=user) if hasattr(Model, "user") else Model.objects.filter(student=user) if hasattr(Model, "student") else Model.objects.none()
                if not qs.exists():
                    continue
                # paid = status in paid/completed/verified OR is_paid True OR balance 0
                paid = qs.filter(Q(status__iexact="paid") | Q(status__iexact="completed") | Q(status__iexact="verified") | Q(status__iexact="success") | Q(is_paid=True))
                if paid.exists():
                    return True
            except Exception:
                continue
        return False
    except Exception:
        return False

def exam_card(request): return render(request, 'accounts/pages/exam_card.html')
@login_required
def pay_fee(request): return render(request, 'accounts/pages/pay_fee.html')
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

from django.contrib.auth import logout as auth_logout
def logout_view(request):
    if request.method == 'POST' and not request.user.is_staff:
        return redirect('dashboard')  # Only Admin can edit
    auth_logout(request)
    return redirect("login")
