from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from django.contrib.auth.views import LogoutView, PasswordResetDoneView, PasswordResetCompleteView
from . import views

urlpatterns = [
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("bulk-approve/", views.bulk_approve, name="bulk_approve"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("bulk-approve/", views.bulk_approve, name="bulk_approve"),
    path("register/", views.register, name="register"),
    path("verify/<uidb64>/<token>/", views.verify_email, name="verify-email"),
    path("login/", views.PortalLoginView.as_view(), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("password-reset/", views.PortalPasswordResetView.as_view(), name="password-reset"),
    path("password-reset/done/", PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", views.PortalPasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path("password-reset/complete/", PasswordResetCompleteView.as_view(template_name="accounts/password_reset_complete.html"), name="password_reset_complete"),
    path('exam-card/', views.exam_card, name='exam_card'),
    path("request-exam-card/", views.request_exam_card, name="request_exam_card"),
    path('pay-fee/', views.pay_fee, name='pay_fee'),
    path('timetable/', views.timetable, name='timetable'),
    path('evaluations/', views.evaluations, name='evaluations'),
    path('gown/', views.gown, name='gown'),
    path('rules/', views.rules, name='rules'),
    path('settings/', views.settings_page, name='settings_page'),
    path("course-registration/", views.course_registration, name="course_registration"),
    path("academic-requisition/", views.academic_requisition, name="academic_requisition"),
    path("clearance-request/", views.clearance_request, name="clearance_request"),
    path("supervisor-nomination/", views.supervisor_nomination, name="supervisor_nomination"),
    path("supervisor-profile/", TemplateView.as_view(template_name="accounts/supervisor_profile.html"), name="supervisor_profile"),
    path("thesis-dashboard/", views.thesis_dashboard, name="thesis_dashboard"),
    path("thesis/", views.thesis_dashboard, name="thesis_dashboard2"),
    path("supervisors/", views.supervisors, name="supervisors"),
    path("supervisors/<int:pk>/", views.supervisor_detail, name="supervisor_detail"),
    path("fee-statement/", TemplateView.as_view(template_name="accounts/fee_statement.html"), name="fee_statement"),
    path("receipts/", views.receipts, name="receipts"),
    path("receipts/<int:pk>/", views.receipt_detail, name="receipt_detail"),
    path("transcript/", TemplateView.as_view(template_name="accounts/transcript.html"), name="transcript"),
    path("services/", TemplateView.as_view(template_name="accounts/services_dashboard.html"), name="services_dashboard"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("password-change/", auth_views.PasswordChangeView.as_view(template_name="accounts/password_change.html", success_url="/accounts/password-change/done/"), name="password_change"),
    path("password-change/done/", auth_views.PasswordChangeDoneView.as_view(template_name="accounts/password_change_done.html"), name="password_change_done"),

]
