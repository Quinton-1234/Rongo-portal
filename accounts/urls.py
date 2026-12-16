from django.urls import path
from django.contrib.auth.views import LogoutView, PasswordResetDoneView, PasswordResetCompleteView
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("verify/<uidb64>/<token>/", views.verify_email, name="verify-email"),
    path("login/", views.PortalLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("password-reset/", views.PortalPasswordResetView.as_view(), name="password-reset"),
    path("password-reset/done/", PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", views.PortalPasswordResetConfirmView.as_view(), name="password_reset_confirm"),
    path("password-reset/complete/", PasswordResetCompleteView.as_view(template_name="accounts/password_reset_complete.html"), name="password_reset_complete"),
    path('exam-card/', views.exam_card, name='exam_card'),
    path('pay-fee/', views.pay_fee, name='pay_fee'),
    path('timetable/', views.timetable, name='timetable'),
    path('evaluations/', views.evaluations, name='evaluations'),
    path('gown/', views.gown, name='gown'),
    path('rules/', views.rules, name='rules'),
    path('settings/', views.settings_page, name='settings_page'),
]
