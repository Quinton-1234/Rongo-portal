from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import views
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("", RedirectView.as_view(url='/student-portal/', permanent=False), name="home"),
    path("student-portal/", views.student_portal, name="student_portal"),
    path("admin-portal/", views.admin_portal, name="admin_portal"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
