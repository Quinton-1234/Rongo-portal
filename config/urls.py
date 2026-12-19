from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", views.landing, name="home"),
    path("student/", views.student_portal, name="student_portal"),
    path("admin-portal/", views.admin_portal, name="admin_portal"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("students/", views.student_list, name="student_list"),
    path("staff/", views.staff_list, name="staff_list"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
