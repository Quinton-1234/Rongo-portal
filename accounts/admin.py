import csv
from django.contrib import admin
from django.db.models import Q
from django.http import HttpResponse
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils import timezone
from .models import ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, SupervisorProfile, SupervisorNomination, User, ExamCardRequest, CourseRegistration

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    actions = []
    def has_delete_permission(self, request, obj=None):
        return False
    def has_add_permission(self, request):
        return request.user.is_superuser
    list_display = ("registration_number", "first_name", "last_name", "email", "programme", "year_of_study", "gender", "campus", "is_staff", "last_login", "is_active")
    search_fields = ("registration_number", "first_name", "last_name", "email")
    list_filter = ("programme", "year_of_study", "gender", "campus")
    ordering = ("registration_number",)
    fieldsets = (
        (None, {"fields": ("registration_number", "password")}),
        ("Personal Info", {"fields": ("first_name", "last_name", "email", "date_of_birth", "gender", "campus", "phone", "profile_picture")}),
        ("Academic", {"fields": ("programme", "year_of_study", "role", "email_verified")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {"fields": ("registration_number", "password1", "password2", "first_name", "last_name", "email", "date_of_birth", "gender", "phone", "campus", "programme", "year_of_study")}),
    )


@admin.register(ExamCardRequest)
class ExamCardRequestAdmin(admin.ModelAdmin):
    list_display = ("student", "status", "requested_at", "reviewed_by")
    list_filter = ("status",)
    actions = ["approve_requests", "reject_requests"]
    def approve_requests(self, request, queryset):
        queryset.update(status="approved", reviewed_at=timezone.now(), reviewed_by=request.user)
        for r in queryset:
            u = r.student
            if hasattr(u, "fee_cleared"):
                u.fee_cleared = True
                u.save()
    approve_requests.short_description = "Approve selected requests - Allow Exam Card download"
    def reject_requests(self, request, queryset):
        queryset.update(status="rejected", reviewed_at=timezone.now(), reviewed_by=request.user)

from .models import ClearanceRequest, AcademicRequisition, Payment, Thesis, ThesisStage, SupervisorProfile, SupervisorNomination, Unit

@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "programme", "year_of_study", "semester", "lecturer")
    list_filter = ("programme", "year_of_study", "semester")
    search_fields = ("code", "title", "lecturer")


@admin.register(ClearanceRequest)
class ClearanceRequestAdmin(admin.ModelAdmin):
    list_display = ("student", "reason", "department", "status", "requested_at")
    list_filter = ("status", "reason")
    search_fields = ("student__username", "student__registration_number", "student__first_name")

@admin.register(AcademicRequisition)
class AcademicRequisitionAdmin(admin.ModelAdmin):
    list_display = ("student", "req_type", "status", "requested_at")
    list_filter = ("status", "req_type")
    search_fields = ("student__username", "student__registration_number")

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("student", "amount", "method", "reference", "status", "receipt_number", "created_at")
    list_filter = ("status", "method")
    search_fields = ("student__username", "student__registration_number", "reference", "receipt_number")

@admin.register(Thesis)
class ThesisAdmin(admin.ModelAdmin):
    list_display = ("student", "title", "supervisor", "progress", "created_at")
@admin.register(ThesisStage)
class ThesisStageAdmin(admin.ModelAdmin):
    list_display = ("thesis", "name", "status", "updated_at")
    list_filter = ("status", "name")

@admin.register(SupervisorProfile)
class SupervisorProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "department", "email", "expertise", "office_hours")
    search_fields = ("name", "department", "expertise")

@admin.register(SupervisorNomination)
class SupervisorNominationAdmin(admin.ModelAdmin):
    list_display = ("student", "project_title", "supervisor", "status", "created_at")
    list_filter = ("status", "supervisor")
    search_fields = ("student__username", "project_title")


@admin.register(CourseRegistration)
class CourseRegistrationAdmin(admin.ModelAdmin):
    list_display = ("student_name", "registration_number", "unit", "programme", "registered_at")
    list_filter = ("unit", "student__programme")
    search_fields = ("student__first_name", "student__last_name", "student__registration_number", "unit__code")
    actions = ["export_attendance_csv"]
    def student_name(self, obj): return obj.student.get_full_name() or obj.student.email
    def registration_number(self, obj): return obj.student.registration_number
    def programme(self, obj): return obj.student.programme
    def get_queryset(self, request):
        qs = super().get_queryset(request).select_related("student", "unit")
        if request.user.is_superuser or getattr(request.user, "role", "") in ("admin", "Administrator"):
            return qs
        if getattr(request.user, "role", "") == "lecturer":
            name = (request.user.get_full_name() or "").strip()
            if name:
                return qs.filter(Q(unit__lecturer__iexact=name) | Q(unit__lecturer__icontains=name))
            return qs.none()
        return qs
    def export_attendance_csv(self, request, queryset):
        resp = HttpResponse(content_type="text/csv")
        resp["Content-Disposition"] = "attachment; filename=attendance.csv"
        w = csv.writer(resp)
        w.writerow(["Unit", "Lecturer", "Student Name", "Reg No", "Programme", "Signature"])
        for r in queryset.select_related("student", "unit"):
            w.writerow([f"{r.unit.code} - {r.unit.title}", r.unit.lecturer, r.student.get_full_name(), r.student.registration_number, r.student.programme, ""])
        return resp
    export_attendance_csv.short_description = "Export attendance list (CSV)"
