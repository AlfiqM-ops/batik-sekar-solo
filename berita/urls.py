from django.urls import path
from . import views

app_name = "berita"

urlpatterns = [
    path("", views.BeritaList.as_view(), name="list"),
    path("<int:pk>/", views.BeritaDetail.as_view(), name="detail"),
]