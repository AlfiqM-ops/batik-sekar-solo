from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("akun/", include("accounts.urls")),
    path("berita/", include("berita.urls")),
    path("", include("core.urls")),
]
